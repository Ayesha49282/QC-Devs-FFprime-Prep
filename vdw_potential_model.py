'''
Modeling Van der Waals interactions using Lennard-Jones Potential.
Essential for the FFPrime project on universal pairwise potentials.
Formula: V(r) = 4*epsilon * [(sigma/r)^12 - (sigma/r)^6]
'''

import numpy as np

def lennard_jones_potential(r, epsilon, sigma):
    """
    r: distance between atoms
    epsilon: depth of the potential well
    sigma: distance at which the potential is zero
    """
    term6 = (sigma / r)**6
    term12 = term6**2
    return 4 * epsilon * (term12 - term6)

# Sample calculation for Argon atoms
epsilon_argon = 0.0103  # eV
sigma_argon = 3.40      # Angstroms
distances = np.linspace(3.0, 7.0, 100)

potentials = lennard_jones_potential(distances, epsilon_argon, sigma_argon)

print(f"Minimum potential energy found at: {np.min(potentials):.4f} eV")
