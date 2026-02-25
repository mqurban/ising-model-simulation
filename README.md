# 2D Ising Model Simulation (Interactive)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![Streamlit](https://img.shields.io/badge/Streamlit-App-red) ![Physics](https://img.shields.io/badge/Physics-Statistical%20Mechanics-purple) ![License](https://img.shields.io/badge/License-MIT-green)

## 🧲 Project Overview

This project simulates the **2D Ising Model**, a fundamental model in Statistical Mechanics used to understand **Phase Transitions** in magnetic materials. It uses the **Metropolis-Hastings Algorithm** (a Monte Carlo method) to simulate how atomic spins interact and evolve over time.

### The Physics Problem: "Order vs. Chaos"

Imagine a magnet. Inside, billions of atoms act like tiny compass needles (spins).
*   **Low Temperature:** The atoms want to align with their neighbors (Ferromagnetism). This creates order.
*   **High Temperature:** Heat energy makes the atoms jiggle randomly (Paramagnetism). This creates chaos.
*   **The Critical Point:** At a specific temperature ($T_c \approx 2.269$), the system undergoes a sharp **Phase Transition**.

This project allows you to visualize this battle between Energy (ordering) and Entropy (disordering) in real-time.

---

## 🎮 Interactive Web Interface

I have built an interactive dashboard where you can change the Temperature and Grid Size in real-time to see the phase transition happen before your eyes.

*(Run the app locally to interact)*

### Features

*   **Real-time Simulation:** Watch the spins flip as the Metropolis algorithm runs.
*   **Adjustable Temperature:** Slide from $T=1.0$ (Frozen) to $T=5.0$ (Random) and watch the clusters break apart.
*   **Live Plots:** Track the **Magnetization** (Order Parameter) as it evolves.

---

## 📊 Static Results

### 1. Phase Transition: Magnetization vs. Temperature

The plot below shows the **Order Parameter (Magnetization)** dropping to zero as the temperature increases past the critical point.

![Phase Transition](phase_transition.png)

*Figure 1: The sharp drop in magnetization indicates the phase transition.*

### 2. Visualizing Spin Dynamics

We can see the difference in spin behavior at different temperatures:

| Low Temp ($T=1.0$) | Critical Temp ($T=2.3$) | High Temp ($T=4.0$) |
| :---: | :---: | :---: |
| ![Low Temp](ising_simulation_T1.0.gif) | ![Critical Temp](ising_simulation_T2.3.gif) | ![High Temp](ising_simulation_T4.0.gif) |
| **Ordered (Ferromagnetic)** | **Scale-Invariant Fluctuations** | **Disordered (Paramagnetic)** |

---

## 🚀 How It Works

### The Physics

The energy of the system is given by the Hamiltonian:

$$ H = -J \sum_{\langle i,j \rangle} s_i s_j $$

*   $s_i = \pm 1$ (Spin Up or Down)
*   $J > 0$ (Ferromagnetic interaction constant)
*   $\langle i,j \rangle$ denotes nearest neighbors.

### The Algorithm: Metropolis Monte Carlo

1.  Pick a random spin site.
2.  Calculate the energy change $\Delta E$ if we flip the spin.
3.  If $\Delta E < 0$: Accept the flip (Energy minimized).
4.  If $\Delta E > 0$: Accept with probability $P = e^{-\Delta E / k_B T}$ (Thermal fluctuation).

This algorithm ensures the system reaches **Thermal Equilibrium** following the Boltzmann distribution.

---

## 🛠️ Installation & Usage

### Prerequisites

*   Python 3.8+
*   pip

### 1. Clone the Repository

```bash
git clone https://github.com/mqurban/ising-model-simulation.git
```

### 2. Install Dependencies

```bash
pip install numpy matplotlib streamlit
```

### 3. Run the Interactive App (Recommended)

```bash
streamlit run src/app.py
```

This will open a web browser where you can play with the simulation.

### 4. Run Static Simulation (Phase Transition Plot)

```bash
python src/ising.py
```

### 5. Create Animations

```bash
python src/visualize.py
```

---

## 🔬 Scientific Relevance

The Ising Model is not just about magnets. It is a universal model for:
*   **Binary Alloys:** Atoms A vs Atoms B.
*   **Lattice Gas:** Particle vs Empty Space.
*   **Neural Networks:** Hopfield Networks (Associative Memory).
*   **Sociophysics:** Opinion Dynamics (For vs Against).

---

## 📜 License

This project is open-source and available under the MIT License.
