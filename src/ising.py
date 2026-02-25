import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import os

class IsingModel:
    def __init__(self, size=50, J=1.0):
        """
        Initialize 2D Ising Model.
        Args:
            size (int): Grid size (size x size).
            J (float): Interaction constant (J>0 for ferromagnetism).
        """
        self.size = size
        self.J = J
        # Initialize random spins (+1 or -1)
        self.grid = np.random.choice([-1, 1], size=(size, size))
    
    def metropolis_step(self, T):
        """
        Perform one Monte Carlo step (N^2 flip attempts) using Metropolis algorithm.
        Args:
            T (float): Temperature (in units of J/kB).
        """
        for _ in range(self.size * self.size):
            # Pick a random site
            i = np.random.randint(0, self.size)
            j = np.random.randint(0, self.size)
            
            # Calculate change in energy if we flip this spin
            # H = -J * sum(neighbors * spin)
            # dE = E_new - E_old = -2 * (-J * sum(neighbors * spin)) = 2 * J * spin * sum(neighbors)
            
            spin = self.grid[i, j]
            
            # Periodic boundary conditions (toroidal grid)
            neighbors = (self.grid[(i+1)%self.size, j] +
                         self.grid[(i-1)%self.size, j] +
                         self.grid[i, (j+1)%self.size] +
                         self.grid[i, (j-1)%self.size])
            
            dE = 2 * self.J * spin * neighbors
            
            # Metropolis Criterion
            if dE < 0:
                # Energy decreases, always accept
                self.grid[i, j] *= -1
            elif np.random.rand() < np.exp(-dE / T):
                # Energy increases, accept with probability exp(-dE/T)
                self.grid[i, j] *= -1

    def calculate_magnetization(self):
        """Calculate total magnetization of the grid."""
        return np.abs(np.sum(self.grid)) / (self.size * self.size)

    def calculate_energy(self):
        """Calculate total energy of the grid."""
        energy = 0
        for i in range(self.size):
            for j in range(self.size):
                spin = self.grid[i, j]
                neighbors = (self.grid[(i+1)%self.size, j] +
                             self.grid[i, (j+1)%self.size])
                energy += -self.J * spin * neighbors
        return energy / (self.size * self.size)

def simulate_phase_transition(size=20, steps=1000):
    """
    Simulate the system over a range of temperatures to observe phase transition.
    """
    temperatures = np.linspace(1.0, 4.0, 30)
    magnetizations = []
    energies = []
    
    print(f"Simulating Phase Transition on {size}x{size} grid...")
    
    for T in temperatures:
        model = IsingModel(size=size)
        # Equilibrate
        for _ in range(steps // 2):
            model.metropolis_step(T)
            
        # Collect Data
        M_avg = 0
        E_avg = 0
        measure_steps = steps // 2
        
        for _ in range(measure_steps):
            model.metropolis_step(T)
            M_avg += model.calculate_magnetization()
            E_avg += model.calculate_energy()
            
        magnetizations.append(M_avg / measure_steps)
        energies.append(E_avg / measure_steps)
        print(f"T = {T:.2f} | M = {magnetizations[-1]:.3f}")

    return temperatures, magnetizations, energies

def plot_results(temps, mags, energies):
    """Plot Magnetization and Energy vs Temperature."""
    plt.figure(figsize=(12, 5))
    
    # Magnetization
    plt.subplot(1, 2, 1)
    plt.plot(temps, mags, 'o-', color='blue', label='Magnetization')
    plt.axvline(x=2.269, color='red', linestyle='--', label='Theoretical Tc (2.269)')
    plt.xlabel('Temperature (T)')
    plt.ylabel('Average Magnetization <|M|>')
    plt.title('Phase Transition: Order Parameter')
    plt.legend()
    plt.grid(True)
    
    # Energy
    plt.subplot(1, 2, 2)
    plt.plot(temps, energies, 's-', color='orange', label='Energy')
    plt.axvline(x=2.269, color='red', linestyle='--', label='Theoretical Tc')
    plt.xlabel('Temperature (T)')
    plt.ylabel('Average Energy <E>')
    plt.title('Energy vs Temperature')
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig('phase_transition.png')
    print("Results saved to phase_transition.png")

if __name__ == "__main__":
    # Run Phase Transition Simulation
    temps, mags, energies = simulate_phase_transition(size=30, steps=2000)
    plot_results(temps, mags, energies)
