'''
Calculating Pairwise Forces from Potential Energy.
Essential for Molecular Dynamics and FFPrime's force field parameterization.
Force is the negative derivative of Potential: F(r) = -dV/dr
'''

import numpy as np

def calculate_vdw_force(r, epsilon, sigma):
    """
    Calculates the force between two atoms based on the LJ potential.
    """
    # Force formula derived from LJ potential
    # F(r) = 24 * epsilon * [2*(sigma/r)^12 - (sigma/r)^6] / r
    
    ratio = sigma / r
    term6 = ratio**6
    term12 = term6**2
    force = (24 * epsilon / r) * (2 * term12 - term6)
    return force

# Parameters for a simple molecular interaction
epsilon = 0.0103  # Energy well depth
sigma = 3.40      # Van der Waals radius
r_dist = np.linspace(3.0, 5.0, 5) # Distances in Angstroms

print(f"{'Distance (r)':<15} | {'Force (F)':<15}")
print("-" * 35)

for r in r_dist:
    f = calculate_vdw_force(r, epsilon, sigma)
    direction = "Repulsive" if f > 0 else "Attractive"
    print(f"{r:<15.2f} | {f:<15.4e} ({direction})")
