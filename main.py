#!/usr/bin/env python3
"""
Main entry point for O-RAN load balancing simulator.

Run a complete simulation with realistic parameters.
"""

import json
import numpy as np
from simulator import RANSimulator
from config import REALISTIC_SCENARIO
from evaluation.baseline import ThresholdBaseline


def run_simulation_episode(episode_id, config, duration=100):
    """
    Run a single simulation episode.

    Args:
        episode_id: Episode number
        config: Configuration dictionary
        duration: Simulation duration in seconds

    Returns:
        dict: Results from this episode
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

    return results


def main():
    """Main function."""
    print("\n" + "="*60)
    print("O-RAN Load Balancing Simulator")
    print("="*60)

    # Configuration
    config = REALISTIC_SCENARIO
    print(f"\nConfiguration:")
    print(f"  Cells: {config['num_cells']}")
    print(f"  Bandwidth: {config['cell_config']['bandwidth_mhz']} MHz")
    print(f"  PRBs per cell: {config['cell_config']['num_prb']}")
    print(f"  Traffic mix: 30% low, 50% medium, 20% high")

    # Run short test simulation
    print(f"\nRunning TEST simulation...")
    results = run_simulation_episode(
        episode_id=0,
        config=config,
        duration=120  # 2 minutes for quick test
    )

    # Save results
    output_file = 'test_results.json'
    with open(output_file, 'w') as f:
        # Convert numpy types to JSON serializable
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
        print(f"\nLoad Imbalance Statistics:")
        print(f"  Min: {np.min(metrics_array):.2f}%")
        print(f"  Max: {np.max(metrics_array):.2f}%")
        print(f"  Mean: {np.mean(metrics_array):.2f}%")
        print(f"  Std: {np.std(metrics_array):.2f}%")

    print(f"\n✅ Simulator test completed successfully!")
    print(f"\nTo run full training simulation:")
    print(f"  python train.py")
    print(f"\nTo evaluate against baseline:")
    print(f"  python evaluate.py")


if __name__ == '__main__':
    main()
