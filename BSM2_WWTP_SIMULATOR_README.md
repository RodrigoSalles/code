# BSM2 WWTP Simulator Visualization

This project implements a visualization of the **Benchmark Simulation Model No. 2 (BSM2)** for wastewater treatment plants (WWTP). The BSM2 is a comprehensive benchmark model used in the water industry to evaluate control strategies and operational improvements in wastewater treatment facilities.

## Overview

The BSM2 model represents a complete wastewater treatment plant with biological nutrient removal (BNR) capabilities. It includes:
- Primary clarifier
- Five biological reactor tanks (for carbon oxidation, nitrification, and denitrification)
- Secondary clarifier
- Return activated sludge system
- Waste activated sludge system

## Files Generated

1. `bsm2_wwtp_simulator.py` - Main simulation script
2. `bsm2_wwtp_layout.png` - Layout visualization of the WWTP
3. `bsm2_wwtp_performance.png` - Performance metrics over time
4. `bsm2_wwtp_processes.png` - Process profiles and tank volumes
5. `bsm2_wwtp_visualization.html` - Web-based visualization page

## BSM2 Model Components

### Process Units
- **Primary Clarifier**: Removes settleable solids from influent wastewater
- **Biological Reactors (5 tanks)**: Perform carbon oxidation, nitrification, and denitrification
- **Secondary Clarifier**: Separates treated water from biological solids
- **Return Activated Sludge (RAS)**: Returns biological solids to the process
- **Waste Activated Sludge (WAS)**: Removes excess biological solids

### Key Performance Indicators
- Chemical Oxygen Demand (COD) removal
- Ammonia (NH4-N) removal
- Biomass concentration control
- Nutrient removal efficiency

## Simulation Parameters

The simulator implements the following key BSM2 characteristics:
- 7-day simulation period with hourly time steps
- Standard BSM2 influent conditions (COD: 300 mg/L, NH4-N: 40 mg/L)
- Five-reactor biological treatment system
- Recycle flows and biomass management

## Usage

To run the simulation and generate visualizations:

```bash
python bsm2_wwtp_simulator.py
```

## Significance

The BSM2 model is widely used in the water industry for:
- Evaluating control strategies
- Testing operational optimization algorithms
- Research and development of new treatment technologies
- Training and education

This visualization helps understand how the different components of a modern wastewater treatment plant work together to achieve effective biological nutrient removal.