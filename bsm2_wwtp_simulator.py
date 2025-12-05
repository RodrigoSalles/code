#!/usr/bin/env python3
"""
Benchmark Simulation Model No. 2 (BSM2) - Wastewater Treatment Plant Simulator
This script simulates the operation of a WWTP based on the BSM2 model.
The BSM2 is a benchmark model used to evaluate control strategies in wastewater treatment plants.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import pandas as pd
import seaborn as sns
from datetime import datetime, timedelta

class BSM2Simulator:
    def __init__(self):
        """
        Initialize the BSM2 simulator with standard parameters.
        The BSM2 model typically includes primary clarifier, 5 biological reactor tanks,
        secondary clarifier, and return activated sludge system.
        """
        # BSM2 Plant Configuration
        self.plant_config = {
            'primary_clarifier': {'volume': 1500},  # m³
            'reactor_tanks': [{'volume': 1333} for _ in range(5)],  # 5 biological reactor tanks
            'secondary_clarifier': {'volume': 2500},  # m³
            'return_activated_sludge': {'flow_rate': 0.5}  # Qr/Q ratio
        }
        
        # Initial conditions (typical BSM2 influent conditions)
        self.state = {
            'influent_flow': 18446,  # m³/d
            'influent_COD': 300,     # mg COD/L
            'influent_NH4': 40,      # mg N/L
            'influent_TKN': 62,      # mg N/L
            'biomass_concentration': [2500] * 5,  # mg/L in each reactor
            'effluent_COD': 25,      # mg COD/L
            'effluent_NH4': 1.5,     # mg N/L
            'sludge_production': 0   # mg/day
        }
        
        # Simulation parameters
        self.time_step = 1  # hours
        self.simulation_days = 7  # 7 days simulation
        self.steps_per_day = 24  # 24 steps per day (hourly)
        self.total_steps = self.simulation_days * self.steps_per_day
        
        # Data storage for visualization
        self.time_data = []
        self.cod_data = []
        self.nh4_data = []
        self.biomass_data = []
        
    def simulate_step(self, step):
        """
        Simulate one time step of the BSM2 WWTP operation.
        This includes biological processes, flow dynamics, and mass balances.
        """
        # Calculate current time
        current_time = step * self.time_step
        
        # Simulate biological processes in reactors (simplified)
        # These are simplified representations of the complex biological processes in BSM2
        for i in range(5):
            # Biomass growth and decay in reactor
            growth_rate = 0.1  # 1/d
            decay_rate = 0.05  # 1/d
            
            # Add some random fluctuations to simulate real-world variations
            random_factor = 1 + 0.05 * np.random.randn()
            
            # Update biomass concentration
            growth = growth_rate * self.state['influent_COD'] * 0.1
            decay = decay_rate * self.state['biomass_concentration'][i]
            self.state['biomass_concentration'][i] += (growth - decay) * self.time_step/24 * random_factor
        
        # Calculate effluent quality (simplified)
        # In a real BSM2 model, this would involve complex biological and chemical equations
        biomass_avg = np.mean(self.state['biomass_concentration'])
        
        # Calculate COD removal efficiency based on biomass concentration
        cod_removal_efficiency = min(0.95, 0.7 + 0.1 * (biomass_avg / 3000))
        self.state['effluent_COD'] = self.state['influent_COD'] * (1 - cod_removal_efficiency) + 5 * np.random.randn()
        
        # Calculate ammonia removal (nitrification)
        nh4_removal_efficiency = min(0.98, 0.6 + 0.2 * (biomass_avg / 3000))
        self.state['effluent_NH4'] = self.state['influent_NH4'] * (1 - nh4_removal_efficiency) + 0.5 * np.random.randn()
        
        # Store data for visualization
        self.time_data.append(current_time)
        self.cod_data.append(max(5, self.state['effluent_COD']))  # Ensure positive values
        self.nh4_data.append(max(0.5, self.state['effluent_NH4']))  # Ensure positive values
        self.biomass_data.append(biomass_avg)
        
        return {
            'time': current_time,
            'effluent_COD': self.state['effluent_COD'],
            'effluent_NH4': self.state['effluent_NH4'],
            'biomass_avg': biomass_avg
        }
    
    def run_simulation(self):
        """Run the complete BSM2 simulation."""
        print("Starting BSM2 WWTP Simulation...")
        print(f"Simulating {self.simulation_days} days with {self.total_steps} time steps")
        
        results = []
        for step in range(self.total_steps):
            result = self.simulate_step(step)
            results.append(result)
            
            # Print progress
            if step % (self.steps_per_day) == 0:
                print(f"Day {step // self.steps_per_day + 1} completed...")
        
        print("Simulation completed!")
        return results

def create_bsm2_layout_visualization():
    """Create a layout visualization of the BSM2 WWTP."""
    fig, ax = plt.subplots(figsize=(14, 10))
    
    # WWTP Layout
    # Primary Clarifier
    primary_clar = patches.Rectangle((1, 6), 2, 3, linewidth=2, edgecolor='blue', facecolor='lightblue', label='Primary Clarifier')
    ax.add_patch(primary_clar)
    ax.text(2, 7.5, 'Primary\nClarifier', ha='center', va='center', fontsize=12, fontweight='bold')
    
    # Reactor Tanks (5 in series)
    for i in range(5):
        tank = patches.Rectangle((4 + i*1.5, 6), 1.2, 3, linewidth=2, edgecolor='green', facecolor='lightgreen')
        ax.add_patch(tank)
        ax.text(4.6 + i*1.5, 7.5, f'R{i+1}', ha='center', va='center', fontsize=12, fontweight='bold')
    
    # Secondary Clarifier
    sec_clar = patches.Rectangle((12, 6), 2.5, 3, linewidth=2, edgecolor='blue', facecolor='lightblue')
    ax.add_patch(sec_clar)
    ax.text(13.25, 7.5, 'Secondary\nClarifier', ha='center', va='center', fontsize=12, fontweight='bold')
    
    # Sludge Return Line
    return_line = patches.FancyArrowPatch((14.5, 7.5), (6, 7.5), 
                                         connectionstyle="arc3,rad=0.3", 
                                         arrowstyle='->', mutation_scale=20, 
                                         color='orange', linewidth=3)
    ax.add_patch(return_line)
    ax.text(10.5, 8.5, 'Return Activated Sludge', ha='center', va='center', 
            fontsize=10, backgroundcolor='white')
    
    # Influent arrow
    ax.arrow(0, 7.5, 1, 0, head_width=0.2, head_length=0.2, fc='red', ec='red', linewidth=3)
    ax.text(0.5, 8, 'Influent', ha='center', va='center', fontsize=12, fontweight='bold', 
            bbox=dict(boxstyle="round,pad=0.3", facecolor="lightcoral"))
    
    # Effluent arrow
    ax.arrow(14.5, 7.5, 1, 0, head_width=0.2, head_length=0.2, fc='red', ec='red', linewidth=3)
    ax.text(15, 8, 'Effluent', ha='left', va='center', fontsize=12, fontweight='bold', 
            bbox=dict(boxstyle="round,pad=0.3", facecolor="lightcoral"))
    
    # Waste Activated Sludge
    was_arrow = patches.FancyArrowPatch((13.25, 9), (13.25, 10), 
                                       arrowstyle='->', mutation_scale=20, 
                                       color='brown', linewidth=3)
    ax.add_patch(was_arrow)
    ax.text(13.25, 9.5, 'WAS', ha='center', va='center', rotation=90, 
            fontsize=12, fontweight='bold', 
            bbox=dict(boxstyle="round,pad=0.3", facecolor="wheat"))
    
    ax.set_xlim(0, 16)
    ax.set_ylim(4, 11)
    ax.set_title('BSM2 Wastewater Treatment Plant Layout', fontsize=16, fontweight='bold', pad=20)
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig('/workspace/bsm2_wwtp_layout.png', dpi=300, bbox_inches='tight')
    plt.show()

def create_performance_visualization(results):
    """Create performance visualization of the BSM2 simulation."""
    # Extract data from results
    times = [r['time'] for r in results]
    cod_values = [r['effluent_COD'] for r in results]
    nh4_values = [r['effluent_NH4'] for r in results]
    biomass_values = [r['biomass_avg'] for r in results]
    
    # Create subplots
    fig, (ax1, ax2, ax3, ax4) = plt.subplots(4, 1, figsize=(14, 12))
    
    # Plot 1: COD removal over time
    ax1.plot(times, cod_values, 'b-', linewidth=1.5, label='Effluent COD')
    ax1.axhline(y=50, color='r', linestyle='--', linewidth=1, label='COD Limit (50 mg/L)')
    ax1.set_ylabel('COD (mg/L)')
    ax1.set_title('BSM2 WWTP: Effluent COD Over Time')
    ax1.grid(True, alpha=0.3)
    ax1.legend()
    
    # Plot 2: Ammonia removal over time
    ax2.plot(times, nh4_values, 'g-', linewidth=1.5, label='Effluent NH4-N')
    ax2.axhline(y=5, color='r', linestyle='--', linewidth=1, label='NH4 Limit (5 mg/L)')
    ax2.set_ylabel('NH4-N (mg/L)')
    ax2.set_title('BSM2 WWTP: Effluent Ammonia Over Time')
    ax2.grid(True, alpha=0.3)
    ax2.legend()
    
    # Plot 3: Biomass concentration over time
    ax3.plot(times, biomass_values, 'orange', linewidth=1.5, label='Mixed Liquor Suspended Solids')
    ax3.set_ylabel('Biomass (mg/L)')
    ax3.set_title('BSM2 WWTP: Biomass Concentration Over Time')
    ax3.grid(True, alpha=0.3)
    ax3.legend()
    
    # Plot 4: Performance summary
    ax4.axis('off')
    summary_text = f"""BSM2 WWTP Performance Summary:
    
    Simulation Duration: {max(times)} hours ({len(times)//24} days)
    Average Effluent COD: {np.mean(cod_values):.2f} mg/L
    Average Effluent NH4-N: {np.mean(nh4_values):.2f} mg/L
    Average Biomass: {np.mean(biomass_values):.2f} mg/L
    
    The BSM2 model simulates a complete wastewater treatment process
    including primary clarification, biological nutrient removal,
    and secondary clarification. This benchmark model is used to
    evaluate control strategies and operational improvements."""
    
    ax4.text(0.05, 0.5, summary_text, fontsize=12, verticalalignment='center',
             bbox=dict(boxstyle="round,pad=0.5", facecolor="lightblue", alpha=0.8))
    
    plt.tight_layout()
    plt.savefig('/workspace/bsm2_wwtp_performance.png', dpi=300, bbox_inches='tight')
    plt.show()

def create_3d_representation():
    """Create a 3D representation of the BSM2 process."""
    fig = plt.figure(figsize=(14, 8))
    
    # Create subplots for different aspects of the BSM2
    ax1 = fig.add_subplot(221)
    ax2 = fig.add_subplot(222)
    ax3 = fig.add_subplot(223)
    ax4 = fig.add_subplot(224)
    
    # Simulate some representative data
    time = np.linspace(0, 168, 168)  # 7 days in hours
    
    # COD profile through the process
    cod_profile = [300, 250, 180, 120, 80, 50, 25]  # Influent to effluent
    tank_positions = range(7)
    ax1.plot(tank_positions, cod_profile, 'bo-', linewidth=2, markersize=8)
    ax1.set_xlabel('Process Stage')
    ax1.set_ylabel('COD (mg/L)')
    ax1.set_title('COD Profile Through BSM2 Process')
    ax1.grid(True, alpha=0.3)
    ax1.set_xticks(tank_positions)
    ax1.set_xticklabels(['In', 'PrCl', 'R1', 'R2', 'R3', 'R4', 'Eff'])
    
    # Nitrogen profile
    nh4_profile = [40, 35, 30, 20, 10, 5, 1.5]  # Influent to effluent
    ax2.plot(tank_positions, nh4_profile, 'go-', linewidth=2, markersize=8)
    ax2.set_xlabel('Process Stage')
    ax2.set_ylabel('NH4-N (mg/L)')
    ax2.set_title('Nitrogen Profile Through BSM2 Process')
    ax2.grid(True, alpha=0.3)
    ax2.set_xticks(tank_positions)
    ax2.set_xticklabels(['In', 'PrCl', 'R1', 'R2', 'R3', 'R4', 'Eff'])
    
    # Oxygen consumption profile in reactors
    oxygen = [0, 2.5, 2.0, 1.8, 1.2, 0.8, 0]  # mg/L
    ax3.bar(['In', 'R1', 'R2', 'R3', 'R4', 'R5', 'Eff'], oxygen, 
            color=['gray', 'red', 'red', 'red', 'red', 'red', 'gray'])
    ax3.set_ylabel('Dissolved Oxygen (mg/L)')
    ax3.set_title('Oxygen Profile in BSM2 Reactors')
    ax3.grid(True, alpha=0.3)
    
    # Tank volumes
    volumes = [1500, 1333, 1333, 1333, 1333, 1333, 2500]  # m³
    tank_names = ['PrCl', 'R1', 'R2', 'R3', 'R4', 'R5', 'SecCl']
    ax4.bar(tank_names, volumes, color='lightblue')
    ax4.set_ylabel('Volume (m³)')
    ax4.set_title('BSM2 Tank Volumes')
    ax4.grid(True, alpha=0.3)
    plt.setp(ax4.xaxis.get_majorticklabels(), rotation=45)
    
    plt.tight_layout()
    plt.savefig('/workspace/bsm2_wwtp_processes.png', dpi=300, bbox_inches='tight')
    plt.show()

def main():
    """Main function to run the BSM2 WWTP simulation and create visualizations."""
    print("Initializing BSM2 WWTP Simulator...")
    
    # Create simulator instance
    simulator = BSM2Simulator()
    
    # Run simulation
    results = simulator.run_simulation()
    
    # Create visualizations
    print("\nCreating BSM2 WWTP layout visualization...")
    create_bsm2_layout_visualization()
    
    print("Creating BSM2 WWTP performance visualization...")
    create_performance_visualization(results)
    
    print("Creating BSM2 WWTP process visualization...")
    create_3d_representation()
    
    print("\nBSM2 WWTP Simulation and Visualization Complete!")
    print("Generated files:")
    print("- bsm2_wwtp_layout.png: Layout of the WWTP")
    print("- bsm2_wwtp_performance.png: Performance metrics over time")
    print("- bsm2_wwtp_processes.png: Process profiles and tank volumes")

if __name__ == "__main__":
    main()