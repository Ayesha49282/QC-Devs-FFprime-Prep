FFprime-Prep: Molecular Dispersion Studies 🧪
​This repository is dedicated to the preparation and initial implementation of the FFprime project for GSoC 2026. The goal is to develop a Python module to calculate long range dispersion interactions (C_6/r^6) using Atoms In Molecules (AIM) theory.
​🚀 Project Overview
​The FFprime project focuses on:
​Extracting atomic properties from AIM output files.
​Implementing efficient dispersion energy calculations using NumPy 🧮.
​Providing a user friendly Python interface for computational chemistry workflows.
​🛠 Tech Stack
​Language: Python 🐍
​Libraries: NumPy, SciPy
​Concepts: Quantum Chemistry, Dispersion Forces, AIM Theory


### 🧪 Implemented Research Scripts

* `vdw_potential_model.py`: Basic Lennard-Jones potential implementation for molecular dispersion.
* `pairwise_force_calculation.py`: Computing interatomic forces to understand repulsion/attraction zones.
* `atomic_vdw_comparison.py`: Comparative study of interaction energies across different noble gas species using specific $C_6$ related parameters.
* `vdw_potential_with_fix.py`: Handling singularities ($r=0$) and applying potential shifting for smooth cut-offs.
