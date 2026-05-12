#!/usr/bin/env python3
"""
Visualize the O-RAN scenario with network topology and metrics.

Creates plots showing:
1. Network topology (cells and coverage areas)
2. User distribution snapshots at different times
3. Metrics evolution over simulation time
"""

import sys
import os
import json
import glob
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
from simulator import RANSimulator
from simulator.scenario import create_urban_scenario
from visualization import plot_scenario_overview, plot_network_state, plot_metrics_over_time
from config import REALISTIC_SCENARIO


def main():
    print("\n" + "="*70)
    print("O-RAN SCENARIO VISUALIZATION")
    print("="*70)

    # Generate timestamp for this run
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    print(f"\n🕐 Scenario ID: {timestamp}")

    # Create scenario folder
    scenario_dir = f'figures/scenario_{timestamp}'
    os.makedirs(scenario_dir, exist_ok=True)
    print(f"   📁 Created folder: {scenario_dir}")

    # Step 1: Show scenario topology
    print("\n1️⃣  Creating urban scenario with 4 cells...")
    cells = create_urban_scenario()

    for cell in cells:
        print(f"   Cell {cell.cell_id}: position ({cell.x}, {cell.y})")

    # Plot scenario overview
    print("\n2️⃣  Plotting network topology...")
    title = f"O-RAN Urban Scenario (500m × 500m)\n[ID: {timestamp}]"
    fig1, ax1 = plot_scenario_overview(cells, title=title)
    filename = f'{scenario_dir}/scenario_topology.png'
    fig1.savefig(filename, dpi=150, bbox_inches='tight')
    print(f"   ✅ Saved: scenario_topology.png")
    plt.close(fig1)

    # Step 2: Run simulation
    print("\n3️⃣  Running 300-second simulation to collect user positions and metrics...")
    config = REALISTIC_SCENARIO.copy()
    config['simulation_config']['duration_seconds'] = 300

    simulator = RANSimulator(config)
    results = simulator.run(duration=300)

    print(f"   ✅ Simulation completed")
    print(f"      - Total users: {results['total_users']}")
    print(f"      - Metrics collected: {len(results['metrics_history'])} timesteps")
    print(f"      - Handovers: {len(results['handover_history'])}")

    # Step 3: Plot network state at different times
    print("\n4️⃣  Plotting network state snapshots...")

    snapshot_times = [30, 150, 300]
    for t in snapshot_times:
        # Get users at time t
        users_by_cell = {cell.cell_id: [] for cell in cells}

        for user in simulator.users.values():
            if user.arrival_time <= t and (user.departure_time is None or user.departure_time > t):
                users_by_cell[user.cell_id].append(user)

        fig, ax = plot_network_state(cells, users_by_cell, timestamp=t)
        filename = f'{scenario_dir}/network_state_t{t}s.png'
        fig.savefig(filename, dpi=150, bbox_inches='tight')
        print(f"   ✅ Saved: network_state_t{t}s.png")
        plt.close(fig)

    # Step 4: Plot metrics over time
    print("\n5️⃣  Plotting metrics evolution...")
    fig = plot_metrics_over_time(results['metrics_history'])
    filename = f'{scenario_dir}/metrics_evolution.png'
    fig.savefig(filename, dpi=150, bbox_inches='tight')
    print(f"   ✅ Saved: metrics_evolution.png")
    plt.close(fig)

    # Step 5: Save metadata
    print("\n6️⃣  Saving scenario metadata...")
    metadata = {
        'scenario_id': timestamp,
        'timestamp': datetime.now().isoformat(),
        'duration_seconds': results['duration'],
        'total_users': results['total_users'],
        'num_cells': simulator.config['num_cells'],
        'arrival_rate': simulator.config['traffic_config']['user_arrival_rate'],
        'traffic_mix': simulator.config['traffic_config']['traffic_mix'],
    }

    if results['metrics_history']:
        metrics_array = np.array([m['load_imbalance'] for m in results['metrics_history']])
        metadata['load_imbalance_stats'] = {
            'min': float(np.min(metrics_array)),
            'max': float(np.max(metrics_array)),
            'mean': float(np.mean(metrics_array)),
            'std': float(np.std(metrics_array)),
        }

    metadata_file = f'{scenario_dir}/metadata.json'
    with open(metadata_file, 'w') as f:
        json.dump(metadata, f, indent=2)
    print(f"   ✅ Saved: metadata.json")

    # Step 6: Print statistics
    print("\n7️⃣  Final Statistics:")
    if results['metrics_history']:
        final = results['metrics_history'][-1]
        print(f"   Load Imbalance: {final['load_imbalance']:.2f}%")
        print(f"   Fairness (Jain): {final['fairness']:.3f}")
        print(f"   Avg Throughput: {final['avg_throughput']:.2f} Mbps")
        print(f"   Total Users: {final['total_users']}")

    # Step 7: Create/Update scenario index
    print("\n8️⃣  Creating scenario index...")
    scenario_dirs = sorted(glob.glob('figures/scenario_*/'))

    index = {
        'total_scenarios': len(scenario_dirs),
        'latest_scenario_id': timestamp,
        'scenarios': []
    }

    for scenario_folder in scenario_dirs:
        metadata_file = f'{scenario_folder}metadata.json'
        if os.path.exists(metadata_file):
            with open(metadata_file, 'r') as f:
                scenario_data = json.load(f)
                index['scenarios'].append(scenario_data)

    with open('figures/SCENARIO_INDEX.json', 'w') as f:
        json.dump(index, f, indent=2)
    print(f"   ✅ Index updated: {len(scenario_dirs)} scenarios")

    print("\n" + "="*70)
    print("✅ Visualization complete!")
    print(f"\n🆔 Scenario ID: {timestamp}")
    print(f"\n📁 Folder Structure:")
    print(f"   figures/")
    print(f"   └── scenario_{timestamp}/")
    print(f"       ├── scenario_topology.png")
    print(f"       ├── network_state_t*.png")
    print(f"       ├── metrics_evolution.png")
    print(f"       └── metadata.json")
    print(f"   └── SCENARIO_INDEX.json (all scenarios)")
    print("\nTo view this scenario:")
    print(f"   ls -lh figures/scenario_{timestamp}/")
    print("="*70 + "\n")

    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
