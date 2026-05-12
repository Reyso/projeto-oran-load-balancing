#!/usr/bin/env python3
"""
Heavy load scenario configurations for O-RAN simulator.

Test different load conditions to see load imbalance effects.
"""

import json
import numpy as np
import matplotlib.pyplot as plt
from simulator import RANSimulator
from simulator.scenario import create_urban_scenario
from visualization import plot_metrics_over_time
from config import REALISTIC_SCENARIO


# Scenario 1: Light Load (baseline - atual)
LIGHT_LOAD = {
    **REALISTIC_SCENARIO,
    'traffic_config': {
        **REALISTIC_SCENARIO['traffic_config'],
        'user_arrival_rate': 0.05,  # 1 user per 20s
        'traffic_mix': {
            'low_demand': 0.3,
            'medium_demand': 0.5,
            'high_demand': 0.2,
        }
    }
}

# Scenario 2: Medium Load
MEDIUM_LOAD = {
    **REALISTIC_SCENARIO,
    'traffic_config': {
        **REALISTIC_SCENARIO['traffic_config'],
        'user_arrival_rate': 0.15,  # 1 user per 6-7 seconds
        'traffic_mix': {
            'low_demand': 0.2,
            'medium_demand': 0.4,
            'high_demand': 0.4,  # More heavy traffic
        }
    }
}

# Scenario 3: Heavy Load
HEAVY_LOAD = {
    **REALISTIC_SCENARIO,
    'traffic_config': {
        **REALISTIC_SCENARIO['traffic_config'],
        'user_arrival_rate': 0.3,   # 1 user per 3 seconds
        'traffic_mix': {
            'low_demand': 0.1,
            'medium_demand': 0.3,
            'high_demand': 0.6,  # 60% heavy traffic
        }
    }
}

# Scenario 4: Extreme Load
EXTREME_LOAD = {
    **REALISTIC_SCENARIO,
    'traffic_config': {
        **REALISTIC_SCENARIO['traffic_config'],
        'user_arrival_rate': 0.5,   # 1 user per 2 seconds
        'traffic_mix': {
            'low_demand': 0.05,
            'medium_demand': 0.15,
            'high_demand': 0.8,  # 80% heavy traffic
        }
    }
}

# Scenario 5: Hotspot (non-uniform load - some cells overloaded)
HOTSPOT_LOAD = {
    **REALISTIC_SCENARIO,
    'traffic_config': {
        **REALISTIC_SCENARIO['traffic_config'],
        'user_arrival_rate': 0.2,   # Medium-high arrival
        'traffic_mix': {
            'low_demand': 0.1,
            'medium_demand': 0.3,
            'high_demand': 0.6,
        }
    }
}


def run_scenario(name, config, duration=600):
    """
    Run a single scenario and visualize results.

    Args:
        name: Scenario name
        config: Configuration dictionary
        duration: Simulation duration in seconds

    Returns:
        dict: Results from simulation
    """
    print(f"\n{'='*70}")
    print(f"🔴 Running: {name}")
    print(f"{'='*70}")

    print(f"\n📊 Configuration:")
    print(f"   Arrival rate: {config['traffic_config']['user_arrival_rate']:.2f} users/sec")
    print(f"   Traffic mix: "
          f"{config['traffic_config']['traffic_mix']['high_demand']*100:.0f}% high demand")
    print(f"   Duration: {duration}s")

    # Create and run simulator
    simulator = RANSimulator(config)
    results = simulator.run(duration=duration)

    # Print results
    if results['metrics_history']:
        metrics_array = np.array([m['load_imbalance'] for m in results['metrics_history']])
        print(f"\n📈 Results:")
        print(f"   Load Imbalance - Min: {np.min(metrics_array):.2f}%")
        print(f"   Load Imbalance - Max: {np.max(metrics_array):.2f}%")
        print(f"   Load Imbalance - Mean: {np.mean(metrics_array):.2f}%")
        print(f"   Total users: {results['total_users']}")

        final = results['metrics_history'][-1]
        print(f"   Final fairness: {final['fairness']:.3f}")

    return simulator, results


def compare_scenarios():
    """Compare multiple load scenarios."""
    print("\n" + "="*70)
    print("🔬 LOAD IMBALANCE COMPARISON - MULTIPLE SCENARIOS")
    print("="*70)

    scenarios = [
        ("Light Load (0.05 users/s)", LIGHT_LOAD, 600),
        ("Medium Load (0.15 users/s)", MEDIUM_LOAD, 600),
        ("Heavy Load (0.30 users/s)", HEAVY_LOAD, 600),
        ("Extreme Load (0.50 users/s)", EXTREME_LOAD, 600),
    ]

    all_results = {}

    for name, config, duration in scenarios:
        simulator, results = run_scenario(name, config, duration)
        all_results[name] = results

    # Create comparison plot
    print("\n\n📊 Creating comparison plot...")
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Load Imbalance Comparison Across Different Load Levels',
                 fontsize=16, fontweight='bold')

    for idx, (name, results) in enumerate(all_results.items()):
        ax = axes[idx // 2, idx % 2]

        if results['metrics_history']:
            timestamps = [m['timestamp'] for m in results['metrics_history']]
            load_imbalance = [m['load_imbalance'] for m in results['metrics_history']]

            ax.plot(timestamps, load_imbalance, linewidth=2.5, color='#FF6B6B', marker='o', markersize=2)
            ax.axhline(y=15, color='green', linestyle='--', label='Good (15%)', linewidth=2)
            ax.axhline(y=25, color='orange', linestyle='--', label='Bad (25%)', linewidth=2)

            mean_imbalance = np.mean(load_imbalance)
            ax.axhline(y=mean_imbalance, color='blue', linestyle=':', label=f'Mean ({mean_imbalance:.2f}%)', linewidth=2)

            ax.set_xlabel('Time (seconds)', fontsize=11)
            ax.set_ylabel('Load Imbalance (σ%)', fontsize=11)
            ax.set_title(name, fontsize=12, fontweight='bold')
            ax.grid(True, alpha=0.3)
            ax.legend()
            ax.set_ylim([0, 50])

    plt.tight_layout()
    plt.savefig('figures/load_imbalance_comparison.png', dpi=150, bbox_inches='tight')
    print("   ✅ Saved: figures/load_imbalance_comparison.png")
    plt.close()


def run_heavy_load_detailed():
    """Run detailed heavy load scenario with longer duration."""
    print("\n" + "="*70)
    print("🔥 DETAILED HEAVY LOAD SCENARIO (1200 seconds = 20 minutes)")
    print("="*70)

    simulator, results = run_scenario("Heavy Load - Extended", HEAVY_LOAD, duration=1200)

    # Save results
    with open('heavy_load_results.json', 'w') as f:
        results_json = {
            'scenario': 'Heavy Load',
            'duration': results['duration'],
            'total_users': results['total_users'],
            'metrics_history': [
                {k: float(v) if isinstance(v, (np.floating, np.integer)) else v
                 for k, v in m.items()}
                for m in results['metrics_history']
            ]
        }
        json.dump(results_json, f, indent=2)

    print("   ✅ Saved: heavy_load_results.json")

    # Generate visualization
    if results['metrics_history']:
        fig = plot_metrics_over_time(results['metrics_history'])
        fig.savefig('figures/metrics_heavy_load.png', dpi=150, bbox_inches='tight')
        print("   ✅ Saved: figures/metrics_heavy_load.png")
        plt.close()


def main():
    """Main function."""
    print("\n" + "="*70)
    print("HEAVY LOAD SCENARIO TESTING")
    print("="*70)

    # Compare multiple scenarios
    compare_scenarios()

    # Run detailed heavy load scenario
    run_heavy_load_detailed()

    print("\n" + "="*70)
    print("✅ Analysis complete!")
    print("="*70)
    print("\nGenerated files:")
    print("  📊 figures/load_imbalance_comparison.png")
    print("  📈 figures/metrics_heavy_load.png")
    print("  📋 heavy_load_results.json")
    print("="*70 + "\n")


if __name__ == '__main__':
    main()
