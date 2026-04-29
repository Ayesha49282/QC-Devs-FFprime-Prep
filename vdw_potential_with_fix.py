'''
Advanced VdW Potential Solver for FFPrime.
Fixes: Unit handling, Numerical stability, and NumPy vectorization.
'''

import numpy as np

def optimized_vdw_potential(r_array, epsilon, sigma):
    """
    Calculates VdW potential for an array of distances.
    Handles small r values to avoid numerical overflow.
    """
    # Converting to numpy array if it's a list
    r = np.array(r_array, dtype=float)
    
    # Error Handling: Prevent division by zero or near-zero values
    # We clip r at a minimum value (e.g., 0.1 Angstrom)
    r = np.clip(r, 0.1, None)
    
    # Core Lennard-Jones calculation
    sr6 = (sigma / r)**6
    potential = 4 * epsilon * (sr6**2 - sr6)
    
    return potential

# Testing with multiple distances
test_r = [2.0, 3.4, 4.0, 10.0]
eps = 0.0103 # Argon epsilon
sig = 3.40   # Argon sigma

energies = optimized_vdw_potential(test_r, eps, sig)

print("Distance (A) | Energy (eV)")
print("-" * 30)
for d, e in zip(test_r, energies):
    status = "(Repulsive)" if d < sig else "(Attractive)"
    print(f"{d:<12.2f} | {e:<12.6f} {status}")
