#!/usr/bin/env python3
"""
Main entry point for O-RAN load balancing simulator.

Runs a complete simulation with visualization of network topology,
user distribution, and performance metrics.
"""

import json
import numpy as np
import matplotlib.pyplot as plt
from simulator import RANSimulator
from simulator.scenario import create_urban_scenario
from visualization import plot_scenario_overview, plot_network_state, plot_metrics_over_time
from config import REALISTIC_SCENARIO


def run_simulation_episode(episode_id, config, duration=100):
    """
    Run a single simulation episode.

    Args:
        episode_id: Episode number
        config: Configuration dictionary
        duration: Simulation duration in seconds

    Returns:
        tuple: (simulator, results) for both code and visualization
    """
    print(f"\n{'='*60}")
    print(f"Episode {episode_id + 1} - Running for {duration}s")
    print(f"{'='*60}")

    # Create simulator
    simulator = RANSimulator(config)

    # Run simulation
    results = simulator.run(duration=duration)

    # Print summary
    final_metrics = simulator.get_final_metrics()
    if final_metrics:
        print(f"\nFinal Metrics:")
        print(f"  Load Imbalance: {final_metrics['load_imbalance']:.2f}%")
        print(f"  Fairness (Jain): {final_metrics['fairness']:.3f}")
        print(f"  Avg Throughput: {final_metrics['avg_throughput']:.2f} Mbps")
        print(f"  Total Users: {final_metrics['total_users']}")
        print(f"  PRB Utilization: {final_metrics['prb_utilization']:.1f}%")

    return simulator, results


def visualize_scenario(simulator, results):
    """
    Visualize the O-RAN scenario with network topology and metrics.

    Args:
        simulator: RANSimulator object with cells and users
        results: Simulation results dict
    """
    print("\n" + "="*60)
    print("📊 VISUALIZING SCENARIO")
    print("="*60)

    # Get cells from simulator
    cells = simulator.cells

    # 1. Plot scenario topology
    print("\n1️⃣  Plotting network topology...")
    fig1, _ = plot_scenario_overview(cells, title="O-RAN Urban Scenario (500m × 500m)")
    fig1.savefig('figures/scenario_topology.png', dpi=150, bbox_inches='tight')
    print("   ✅ Saved: figures/scenario_topology.png")
    plt.close(fig1)

    # 2. Plot network state at key times
    print("\n2️⃣  Plotting network state snapshots...")
    sim_duration = results['duration']
    snapshot_times = [sim_duration // 4, sim_duration // 2, sim_duration]

    for t in snapshot_times:
        # Get users at time t
        users_by_cell = {cell.cell_id: [] for cell in cells}

        for user in simulator.users.values():
            if user.arrival_time <= t and (user.departure_time is None or user.departure_time > t):
                users_by_cell[user.cell_id].append(user)

        fig, _ = plot_network_state(cells, users_by_cell, timestamp=t)
        filename = f'figures/network_state_t{int(t)}s.png'
        fig.savefig(filename, dpi=150, bbox_inches='tight')
        print(f"   ✅ Saved: figures/network_state_t{int(t)}s.png")
        plt.close(fig)

    # 3. Plot metrics over time
    print("\n3️⃣  Plotting metrics evolution...")
    if results['metrics_history']:
        fig = plot_metrics_over_time(results['metrics_history'])
        fig.savefig('figures/metrics_evolution.png', dpi=150, bbox_inches='tight')
        print("   ✅ Saved: figures/metrics_evolution.png")
        plt.close(fig)

    print("\n" + "="*60)
    print("✅ Visualization complete!")
    print("="*60)


def main():
    """Main function."""
    print("\n" + "="*70)
    print("🌐 O-RAN LOAD BALANCING SIMULATOR WITH VISUALIZATION")
    print("="*70)

    # Configuration
    config = REALISTIC_SCENARIO
    print(f"\n📋 Configuration:")
    print(f"  Cells: {config['num_cells']}")
    print(f"  Bandwidth: {config['cell_config']['bandwidth_mhz']} MHz")
    print(f"  PRBs per cell: {config['cell_config']['num_prb']}")
    print(f"  Area: 500m × 500m urban scenario")
    print(f"  Traffic mix: 30% low, 50% medium, 20% high")
    print(f"  Cell layout:")
    print(f"    Cell 0 (NW): (0, 500)")
    print(f"    Cell 1 (NE): (500, 500)")
    print(f"    Cell 2 (SW): (0, 0)")
    print(f"    Cell 3 (SE): (500, 0)")

    # Run simulation
    print(f"\n🚀 Running simulation...")
    simulator, results = run_simulation_episode(
        episode_id=0,
        config=config,
        duration=300  # 5 minutes for better visualization
    )

    # Save results
    output_file = 'test_results.json'
    with open(output_file, 'w') as f:
        results_json = {
            'duration': results['duration'],
            'total_users': results['total_users'],
            'metrics_history': [
                {k: float(v) if isinstance(v, (np.floating, np.integer)) else v
                 for k, v in m.items()}
                for m in results['metrics_history']
            ]
        }
        json.dump(results_json, f, indent=2)

    print(f"\n✅ Results saved to {output_file}")

    # Print statistics
    if results['metrics_history']:
        metrics_array = np.array([m['load_imbalance'] for m in results['metrics_history']])
        print(f"\n📈 Load Imbalance Statistics:")
        print(f"  Min:  {np.min(metrics_array):.2f}%")
        print(f"  Max:  {np.max(metrics_array):.2f}%")
        print(f"  Mean: {np.mean(metrics_array):.2f}%")
        print(f"  Std:  {np.std(metrics_array):.2f}%")

    # Visualize scenario
    visualize_scenario(simulator, results)

    # Print user summary
    print("\n👥 User Summary:")
    print(f"  Total arrivals: {results['total_users']}")
    print(f"  Active at end: {results['metrics_history'][-1]['total_users'] if results['metrics_history'] else 0}")

    # Summary
    print("\n" + "="*70)
    print("✅ SIMULATION AND VISUALIZATION COMPLETE!")
    print("="*70)
    print("\nGenerated files:")
    print("  📊 figures/scenario_topology.png - Network layout with coverage areas")
    print("  📍 figures/network_state_t*.png - User distribution at key times")
    print("  📈 figures/metrics_evolution.png - Load imbalance, fairness, throughput")
    print("  📋 test_results.json - Raw metrics data")
    print("\nDirectory structure:")
    print("  figures/ - All visualization outputs")
    print("\nNext steps:")
    print("  python test_full.py - Run comprehensive test suite")
    print("="*70 + "\n")


if __name__ == '__main__':
    main()
