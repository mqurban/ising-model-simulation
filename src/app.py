import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import time
import io

# --- Page Configuration ---
st.set_page_config(
    page_title="Ising Model Simulation",
    page_icon="⚛️",
    layout="wide"
)

# --- Title & Description ---
st.title("Interactive 2D Ising Model Simulation")
st.markdown("""
This application simulates the **2D Ising Model** using the Metropolis-Hastings algorithm.
Use the sidebar to adjust parameters and observe the phase transition between **Ferromagnetism (Ordered)** and **Paramagnetism (Disordered)**.
""")

# --- Sidebar Controls ---
st.sidebar.header("Simulation Parameters")

SIZE = st.sidebar.slider("Grid Size (N x N)", min_value=10, max_value=100, value=50, step=10)
TEMP = st.sidebar.slider("Temperature (T)", min_value=0.1, max_value=5.0, value=2.27, step=0.1)
J_VAL = st.sidebar.number_input("Coupling Constant (J)", value=1.0)
SPEED = st.sidebar.slider("Simulation Speed (Steps/Frame)", min_value=100, max_value=5000, value=1000, step=100)

st.sidebar.markdown("---")
st.sidebar.markdown(f"**Critical Temperature:** $T_c \\approx {2.269 * J_VAL:.3f}$")

# --- Session State ---
if 'grid' not in st.session_state:
    st.session_state.grid = np.random.choice([-1, 1], size=(SIZE, SIZE))
if 'magnetization' not in st.session_state:
    st.session_state.magnetization = []
if 'simulation_done' not in st.session_state:
    st.session_state.simulation_done = False

# --- Helper Functions ---
def metropolis_step(grid, T, J):
    """Perform Monte Carlo steps."""
    N = grid.shape[0]
    for _ in range(SPEED):
        i = np.random.randint(0, N)
        j = np.random.randint(0, N)
        
        spin = grid[i, j]
        neighbors = (grid[(i+1)%N, j] +
                     grid[(i-1)%N, j] +
                     grid[i, (j+1)%N] +
                     grid[i, (j-1)%N])
        
        dE = 2 * J * spin * neighbors
        
        if dE < 0 or np.random.rand() < np.exp(-dE / T):
            grid[i, j] *= -1
    return grid

def calculate_magnetization(grid):
    return np.abs(np.sum(grid)) / (grid.shape[0]**2)

def save_simulation_image(grid, magnetization):
    """Generate a downloadable image of the current state."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))
    
    # Grid Plot
    ax1.imshow(grid, cmap='coolwarm', vmin=-1, vmax=1)
    ax1.set_title(f"Final Spin Configuration (T={TEMP})")
    ax1.axis('off')
    
    # Magnetization Plot
    ax2.plot(magnetization, color='blue')
    ax2.set_ylim(0, 1.1)
    ax2.set_xlabel("Time Steps")
    ax2.set_ylabel("Magnetization")
    ax2.set_title("Order Parameter History")
    ax2.grid(True)
    
    plt.tight_layout()
    
    # Save to buffer
    buf = io.BytesIO()
    plt.savefig(buf, format="png", dpi=150)
    plt.close(fig)
    buf.seek(0)
    return buf

# --- Layout ---
col1, col2 = st.columns([1, 1])

# --- Simulation Loop Control ---
start_button = st.sidebar.button("Start/Resume Simulation")
reset_button = st.sidebar.button("Reset Grid")

if reset_button:
    st.session_state.grid = np.random.choice([-1, 1], size=(SIZE, SIZE))
    st.session_state.magnetization = []
    st.session_state.simulation_done = False

# --- Visualization ---
placeholder_grid = col1.empty()
placeholder_chart = col2.empty()

# We need a continuous loop if the user pressed start
if start_button:
    # Resize grid if changed
    if st.session_state.grid.shape[0] != SIZE:
         st.session_state.grid = np.random.choice([-1, 1], size=(SIZE, SIZE))
         st.session_state.magnetization = []
    
    # Reset done state when starting
    st.session_state.simulation_done = False

    for i in range(200): # Run for 200 frames when clicked
        # Update Physics
        st.session_state.grid = metropolis_step(st.session_state.grid, TEMP, J_VAL)
        mag = calculate_magnetization(st.session_state.grid)
        st.session_state.magnetization.append(mag)
        
        # Keep chart history reasonable
        if len(st.session_state.magnetization) > 500:
            st.session_state.magnetization.pop(0)

        # Plot Grid
        fig_grid, ax_grid = plt.subplots(figsize=(5, 5))
        ax_grid.imshow(st.session_state.grid, cmap='coolwarm', vmin=-1, vmax=1)
        ax_grid.set_title(f"Spin Configuration (T={TEMP})")
        ax_grid.axis('off')
        placeholder_grid.pyplot(fig_grid)
        plt.close(fig_grid)

        # Plot Magnetization
        fig_chart, ax_chart = plt.subplots(figsize=(5, 3))
        ax_chart.plot(st.session_state.magnetization, color='blue')
        ax_chart.set_ylim(0, 1.1)
        ax_chart.set_xlabel("Time Steps")
        ax_chart.set_ylabel("Magnetization per Spin")
        ax_chart.set_title("Order Parameter Evolution")
        ax_chart.grid(True)
        placeholder_chart.pyplot(fig_chart)
        plt.close(fig_chart)
        
        # Small delay for UI update
        time.sleep(0.01)
    
    # Mark simulation as done after loop finishes
    st.session_state.simulation_done = True
    # Rerun to show buttons immediately
    st.rerun()

# Show static state if not running
if not start_button:
    fig_grid, ax_grid = plt.subplots(figsize=(5, 5))
    ax_grid.imshow(st.session_state.grid, cmap='coolwarm', vmin=-1, vmax=1)
    ax_grid.set_title(f"Spin Configuration (Stopped)")
    ax_grid.axis('off')
    placeholder_grid.pyplot(fig_grid)
    plt.close(fig_grid)
    
    if st.session_state.magnetization:
        fig_chart, ax_chart = plt.subplots(figsize=(5, 3))
        ax_chart.plot(st.session_state.magnetization, color='blue')
        ax_chart.set_ylim(0, 1.1)
        ax_chart.set_title("Order Parameter Evolution")
        ax_chart.grid(True)
        placeholder_chart.pyplot(fig_chart)
        plt.close(fig_chart)

    # --- Download Button (Persistent) ---
    st.markdown("### 📥 Save Results")
    img_buffer = save_simulation_image(st.session_state.grid, st.session_state.magnetization)
    st.download_button(
        label="Download Simulation Result",
        data=img_buffer,
        file_name=f"ising_simulation_T{TEMP}.png",
        mime="image/png"
    )
