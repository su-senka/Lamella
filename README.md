# Lamella Project

The **Lamella Project** simulates lamellar growth in crystalline materials using Laguerre tessellation approximation. It integrates crystallographic principles, computational geometry, and simulation workflows for material characterization.

## Directory Structure

- **core/**: Contains core modules for simulation and analysis:
  - `classes.py`: Defines core entities like `Cell` and `Lamella`.
  - `const.py`: Defines constants used in the computation.
  - `crystal.py`: Defines methods used for crystallographic orientations, developed by L. Heller.
  - `runner.py`: Orchestrates the simulation process.
  - `sa.py`: Handles lamellar growth computation using simulated annealing.
  - `solver.py`: Handles lamellar placement and optimization.
  - `tools.py`: Provides utilities for file handling, Neper integration, and precision assessment.

- **cpp/**: Includes `Feret.cpp` and `Feret_tiny.cpp` for geometric projection calculations, with executables.

- **data/**: Temporarily stores input/output files during simulations.

- **model/**: Contains files that describes the model for computations:
  - `config.json`: File that describes the simulation settings.
  - `NiTi_pm3m.cif`: Files for B2 and B19p structures.
  - `NiTiB19p.cif`: Files for B2 and B19p structures.

- **params/**: Holds input files for the computation that are used in `config.json`.

- **result/**: Holds final results like tessellation files and statistical outputs.

- **main.py**: Entry point for running simulations and assessing precision.

## Key Features

- **Dynamic Lamellae Simulation**: Models twinning in crystalline materials by dynamically generating and placing lamellae.
- **Neper Integration**: Transforms configurations into Neper-compatible formats for tessellation and evaluation.
- **Precision Assessment**: Compares prescribed and Neper-calculated volume fractions, generating histograms and accuracy reports.
- **Customizable Workflows**: Modular design allows for easy extension and adaptation to new use cases.
- **Advanced Placement Algorithms**: Utilizes Matern hard-core processes for lamellar center placement, optimizing widths to meet target volumes.

The project leverages **Neper** for tessellation generation and integrates crystallographic principles for accuracy. Foundational contributions include twinning and orientation handling by L. Heller.

## Usage

1. **Prepare Input Files**: Place tessellation and cell orientation files in the `params/` directory and set simulation parameters in `config.json`.

2. **Run the Simulation**:
   Use the following command to execute the simulation:
   ```bash
   python main.py --config <path_to_config> --assess
   ```

   By default, the configuration is loaded from `model/config.json`. Use the `--assess` flag to evaluate precision after simulation.

3. **Access Results**: Results in `2scale.tess`, `results.json` are stored in `result/` and `data/`, respectively.

## Workflow Overview

The simulation process models lamellar growth through the following steps:
1. **Input Preparation**: Reads tessellation and orientation data and computes twinning parameters.
2. **Lamellar Placement**: Dynamically places lamellae using a hard-core point process and optimizes their widths to achieve target volumes.
3. **Neper Integration**: Transforms data into Neper-compatible formats for tessellation generation.
4. **Precision Assessment**: Compares results with Neper-calculated data, analyzing the accuracy of prescribed volume fractions.

## Model Description

The project uses a Matern hard-core point process to place lamellar centers inside cells, ensuring minimum spacing based on twinning parameters. Given centers and growth rates, the simulation optimizes lamella widths to match target volume fractions. If the optimization fails within a tolerance, the closest solution is saved.

## Dependencies

- **Neper**: Required for tessellation generation and analysis.
- Python Libraries: `numpy`, `pandas`, `matplotlib`, `subprocess`, among others.

## Acknowledgment

This project builds upon foundational work in twinning and orientation handling by L. Heller. Contributions to geometric modeling and crystallographic processing enhance its applicability in material science.
