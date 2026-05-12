#!/usr/bin/env python3
"""
Visualize the O-RAN scenario with network topology and metrics.

Creates plots showing:
1. Network topology (cells and coverage areas)
2. User distribution snapshots at different times
3. Metrics evolution over simulation time
"""

import sys
import matplotlib.pyplot as plt
from simulator import RANSimulator
from simulator.scenario import create_urban_scenario
from visualization import plot_scenario_overview, plot_network_state, plot_metrics_over_time
from config import REALISTIC_SCENARIO


def main():
    print("\n" + "="*70)
    print("O-RAN SCENARIO VISUALIZATION")
    print("="*70)

    # Step 1: Show scenario topology
    print("\n1️⃣  Creating urban scenario with 4 cells...")
    cells = create_urban_scenario()

    for cell in cells:
        print(f"   Cell {cell.cell_id}: position ({cell.x}, {cell.y})")

    # Plot scenario overview
    print("\n2️⃣  Plotting network topology...")
    fig1, ax1 = plot_scenario_overview(cells, title="O-RAN Urban Scenario (500m × 500m)")
    fig1.savefig('figures/scenario_topology.png', dpi=150, bbox_inches='tight')
    print("   ✅ Saved: figures/scenario_topology.png")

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
        filename = f'figures/network_state_t{t}s.png'
        fig.savefig(filename, dpi=150, bbox_inches='tight')
        print(f"   ✅ Saved: figures/network_state_t{t}s.png")

    # Step 4: Plot metrics over time
    print("\n5️⃣  Plotting metrics evolution...")
    fig = plot_metrics_over_time(results['metrics_history'])
    fig.savefig('figures/metrics_evolution.png', dpi=150, bbox_inches='tight')
    print("   ✅ Saved: figures/metrics_evolution.png")

    # Step 5: Print statistics
    print("\n6️⃣  Final Statistics:")
    if results['metrics_history']:
        final = results['metrics_history'][-1]
        print(f"   Load Imbalance: {final['load_imbalance']:.2f}%")
        print(f"   Fairness (Jain): {final['fairness']:.3f}")
        print(f"   Avg Throughput: {final['avg_throughput']:.2f} Mbps")
        print(f"   Total Users: {final['total_users']}")

    print("\n" + "="*70)
    print("✅ Visualization complete!")
    print("   Generated files:")
    print("   - figures/scenario_topology.png (network layout)")
    print("   - figures/network_state_t30s.png (users at 30s)")
    print("   - figures/network_state_t150s.png (users at 150s)")
    print("   - figures/network_state_t300s.png (users at 300s)")
    print("   - figures/metrics_evolution.png (metrics over time)")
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
