'''
Comparing VdW Interactions for different Atomic Species.
Uses specific C6 coefficients and polarizabilities to 
model intermolecular interactions as required by FFPrime.
'''

import numpy as np

# Atomic parameters: { 'Species': (epsilon in eV, sigma in Angstrom) }
atomic_data = {
    'Helium': (0.00088, 2.55),
    'Neon':   (0.00303, 2.82),
    'Argon':  (0.01030, 3.40)
}

def lj_potential(r, eps, sig):
    if r <= 0: return float('inf')
    return 4 * eps * ((sig/r)**12 - (sig/r)**6)

# Comparing interactions at a fixed distance r = 4.0 Angstroms
distance = 4.0

print(f"Comparison of VdW Potentials at r = {distance} A")
print("-" * 45)
print(f"{'Atom Type':<12} | {'Potential Energy (eV)':<20}")
print("-" * 45)

for atom, params in atomic_data.items():
    energy = lj_potential(distance, params[0], params[1])
    print(f"{atom:<12} | {energy:<20.6f}")
