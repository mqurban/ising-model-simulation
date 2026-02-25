import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
import os

# Create an Ising Model class for animation
class IsingModelAnim:
    def __init__(self, size=50, T=2.269):
        self.size = size
        self.T = T
        self.grid = np.random.choice([-1, 1], size=(size, size))
    
    def update(self):
        """Update the grid using Metropolis steps."""
        # Perform multiple steps per frame to speed up animation
        for _ in range(self.size * self.size):
            i = np.random.randint(0, self.size)
            j = np.random.randint(0, self.size)
            spin = self.grid[i, j]
            neighbors = (self.grid[(i+1)%self.size, j] +
                         self.grid[(i-1)%self.size, j] +
                         self.grid[i, (j+1)%self.size] +
                         self.grid[i, (j-1)%self.size])
            dE = 2 * spin * neighbors
            
            if dE < 0 or np.random.rand() < np.exp(-dE / self.T):
                self.grid[i, j] *= -1
        return self.grid

# Create animation function
def animate_ising(size=50, T=2.3, frames=100):
    model = IsingModelAnim(size, T)
    fig, ax = plt.subplots(figsize=(6, 6))
    im = ax.imshow(model.grid, cmap='binary', interpolation='nearest')
    ax.set_title(f"Ising Model Simulation (T={T:.2f})")
    ax.axis('off')
    
    def update(frame):
        new_grid = model.update()
        im.set_array(new_grid)
        return [im]
    
    ani = FuncAnimation(fig, update, frames=frames, interval=50, blit=True)
    ani.save(f"ising_simulation_T{T:.1f}.gif", writer=PillowWriter(fps=15))
    print(f"Animation saved: ising_simulation_T{T:.1f}.gif")

if __name__ == "__main__":
    # Create animations for Low Temp (Ordered), Critical Temp (Fluctuating), High Temp (Random)
    animate_ising(size=50, T=1.0, frames=50) # Low Temp
    animate_ising(size=50, T=2.3, frames=50) # Critical Temp
    animate_ising(size=50, T=4.0, frames=50) # High Temp
