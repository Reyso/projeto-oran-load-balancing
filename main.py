#!/usr/bin/env python3
"""
Main entry point for O-RAN load balancing simulator.

Runs a complete simulation with visualization of network topology,
user distribution, and performance metrics.
"""

import json
import glob
import os
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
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

    # Generate timestamp for this run
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    print(f"\n🕐 Scenario ID: {timestamp}")

    # Create scenario folder
    scenario_dir = f'figures/scenario_{timestamp}'
    os.makedirs(scenario_dir, exist_ok=True)
    print(f"   📁 Created folder: {scenario_dir}")

    # Get cells from simulator
    cells = simulator.cells

    # 1. Plot scenario topology
    print("\n1️⃣  Plotting network topology...")
    title = f"O-RAN Urban Scenario (500m × 500m)\n[ID: {timestamp}]"
    fig1, _ = plot_scenario_overview(cells, title=title)
    filename = f'{scenario_dir}/scenario_topology.png'
    fig1.savefig(filename, dpi=150, bbox_inches='tight')
    print(f"   ✅ Saved: {filename}")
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
        filename = f'{scenario_dir}/network_state_t{int(t)}s.png'
        fig.savefig(filename, dpi=150, bbox_inches='tight')
        print(f"   ✅ Saved: network_state_t{int(t)}s.png")
        plt.close(fig)

    # 3. Plot metrics over time
    print("\n3️⃣  Plotting metrics evolution...")
    if results['metrics_history']:
        fig = plot_metrics_over_time(results['metrics_history'])
        filename = f'{scenario_dir}/metrics_evolution.png'
        fig.savefig(filename, dpi=150, bbox_inches='tight')
        print(f"   ✅ Saved: metrics_evolution.png")
        plt.close(fig)

    # 4. Save scenario metadata
    print("\n4️⃣  Saving scenario metadata...")
    metadata = {
        'scenario_id': timestamp,
        'timestamp': datetime.now().isoformat(),
        'duration_seconds': results['duration'],
        'total_users': results['total_users'],
        'arrival_rate': simulator.config['traffic_config']['user_arrival_rate'],
        'traffic_mix': simulator.config['traffic_config']['traffic_mix'],
        'num_cells': simulator.config['num_cells'],
        'high_demand_percentage': simulator.config['traffic_config']['traffic_mix']['high_demand'] * 100,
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

    # 5. Create README for scenario
    readme_content = f"""# Scenario {timestamp}

## Configuration
- **Scenario ID:** {timestamp}
- **Duration:** {results['duration']} seconds
- **Total Users:** {results['total_users']}
- **Arrival Rate:** {simulator.config['traffic_config']['user_arrival_rate']:.3f} users/second
- **Number of Cells:** {simulator.config['num_cells']}

## Traffic Mix
- Low Demand:    {simulator.config['traffic_config']['traffic_mix']['low_demand']*100:.0f}%
- Medium Demand: {simulator.config['traffic_config']['traffic_mix']['medium_demand']*100:.0f}%
- High Demand:   {simulator.config['traffic_config']['traffic_mix']['high_demand']*100:.0f}%

## Metrics
- Load Imbalance (Min): {metadata['load_imbalance_stats']['min']:.2f}%
- Load Imbalance (Max): {metadata['load_imbalance_stats']['max']:.2f}%
- Load Imbalance (Mean): {metadata['load_imbalance_stats']['mean']:.2f}%
- Load Imbalance (Std): {metadata['load_imbalance_stats']['std']:.2f}%

## Files
- `scenario_topology.png` - Network layout with coverage areas
- `network_state_t*s.png` - User distribution at different times
- `metrics_evolution.png` - Load imbalance, fairness, throughput over time
- `metadata.json` - Full scenario configuration and statistics
"""

    readme_file = f'{scenario_dir}/README.md'
    with open(readme_file, 'w') as f:
        f.write(readme_content)
    print(f"   ✅ Saved: README.md")

    print("\n" + "="*60)
    print("✅ Visualization complete!")
    print("="*60)

    return timestamp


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
        duration=3600  # 5 minutes for better visualization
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
    scenario_id = visualize_scenario(simulator, results)

    # Print user summary
    print("\n👥 User Summary:")
    print(f"  Total arrivals: {results['total_users']}")
    print(f"  Active at end: {results['metrics_history'][-1]['total_users'] if results['metrics_history'] else 0}")

    # Create/Update scenario index
    print("\n📚 Creating scenario index...")
    scenario_dirs = sorted(glob.glob('figures/scenario_*/'))

    index = {
        'total_scenarios': len(scenario_dirs),
        'latest_scenario_id': scenario_id,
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
    print(f"   ✅ Index updated: SCENARIO_INDEX.json ({len(scenario_dirs)} scenarios)")

    # Summary
    print("\n" + "="*70)
    print("✅ SIMULATION AND VISUALIZATION COMPLETE!")
    print("="*70)
    print(f"\n🆔 Scenario ID: {scenario_id}")
    print(f"\n📁 Folder Structure:")
    print(f"   figures/")
    print(f"   └── scenario_{scenario_id}/")
    print(f"       ├── scenario_topology.png")
    print(f"       ├── network_state_t*.png")
    print(f"       ├── metrics_evolution.png")
    print(f"       ├── metadata.json")
    print(f"       └── README.md")
    print(f"   └── SCENARIO_INDEX.json (all scenarios)")
    print("\nTo view this scenario:")
    print(f"  ls -lh figures/scenario_{scenario_id}/")
    print(f"  cat figures/scenario_{scenario_id}/README.md")
    print("\nTo view all scenarios:")
    print("  cat figures/SCENARIO_INDEX.json | python -m json.tool")
    print("="*70 + "\n")


if __name__ == '__main__':
    main()
