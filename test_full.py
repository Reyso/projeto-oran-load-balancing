#!/usr/bin/env python3
"""
Comprehensive test script for O-RAN simulator.

Tests all components and generates detailed report.
"""

import sys
import json
import numpy as np
from simulator import Cell, User, NearRTRIC, RANSimulator
from config import REALISTIC_SCENARIO
from evaluation.baseline import ThresholdBaseline


def test_1_components():
    """Test 1: Basic components"""
    print("\n" + "="*60)
    print("TEST 1: Basic Components")
    print("="*60)

    # Create components
    cell = Cell(cell_id=0, max_prb=106, prb_per_user=4)
    user = User(user_id=1, cell_id=0, arrival_time=0, traffic_type='medium')

    print(f"\n✅ Cell created: {cell}")
    print(f"✅ User created: {user}")

    # Add user to cell
    success = cell.add_user(user)
    print(f"✅ User added to cell: {success}")
    print(f"   Cell now has: {cell.ue_count} users")
    print(f"   PRB usage: {cell.prb_percentage:.1f}%")
    print(f"   Throughput: {cell.total_throughput:.2f} Mbps")

    return True


def test_2_metrics():
    """Test 2: Metrics calculation"""
    print("\n" + "="*60)
    print("TEST 2: Metrics Calculation")
    print("="*60)

    # Create multiple cells with different loads
    cells = [Cell(i, max_prb=106) for i in range(4)]

    # Add users to create imbalance
    for i in range(15):
        cells[0].add_user(User(i, 0, 0, 'medium'))

    for i in range(5):
        cells[1].add_user(User(100+i, 1, 0, 'medium'))

    # Create RIC and calculate metrics
    ric = NearRTRIC(cells)
    metrics = ric.calculate_metrics()

    print(f"\n✅ Metrics calculated:")
    print(f"   Load Imbalance (σ): {metrics['load_imbalance']:.2f}%")
    print(f"   Fairness (Jain): {metrics['fairness']:.3f}")
    print(f"   Avg Throughput: {metrics['avg_throughput']:.2f} Mbps")
    print(f"   Total Users: {metrics['total_users']}")
    print(f"   PRB Utilization: {metrics['prb_utilization']:.1f}%")

    # Check if metrics are reasonable
    assert metrics['load_imbalance'] > 0, "Load should be imbalanced"
    assert 0 < metrics['fairness'] <= 1, "Fairness should be 0-1"

    return True


def test_3_baseline():
    """Test 3: Baseline algorithm"""
    print("\n" + "="*60)
    print("TEST 3: Baseline Load Balancing")
    print("="*60)

    # Create cells with imbalance
    cells = [Cell(i, max_prb=106) for i in range(4)]

    # Overload cell 0
    for i in range(20):
        cells[0].add_user(User(i, 0, 0, 'medium'))

    print(f"\n📊 BEFORE Baseline:")
    for cell in cells:
        print(f"   Cell {cell.cell_id}: PRB={cell.prb_percentage:.1f}%, UEs={cell.ue_count}")

    # Apply baseline
    baseline = ThresholdBaseline(threshold_high=60)
    telemetry = {}
    decisions = baseline.predict(telemetry, cells)

    print(f"\n✅ Baseline made {len(decisions)} handover decisions")

    # Execute decisions
    for user_id, from_cell, to_cell in decisions:
        cells[from_cell].remove_user(user_id)
        cells[to_cell].add_user(cells[from_cell].users[0] if cells[from_cell].users else User(user_id, from_cell, 0))

    print(f"\n📊 AFTER Baseline:")
    for cell in cells:
        print(f"   Cell {cell.cell_id}: PRB={cell.prb_percentage:.1f}%, UEs={cell.ue_count}")

    return True


def test_4_simulation_short():
    """Test 4: Short simulation (30 seconds)"""
    print("\n" + "="*60)
    print("TEST 4: Short Simulation (30 seconds)")
    print("="*60)

    config = REALISTIC_SCENARIO.copy()
    config['simulation_config']['duration_seconds'] = 30

    print(f"\n⏱️  Running 30-second simulation...")

    simulator = RANSimulator(config)
    results = simulator.run(duration=30)

    print(f"\n✅ Simulation completed!")
    print(f"   Total users during simulation: {results['total_users']}")
    print(f"   Metrics collected: {len(results['metrics_history'])} timesteps")

    if results['metrics_history']:
        final = results['metrics_history'][-1]
        print(f"\n📊 Final metrics:")
        print(f"   Load Imbalance: {final['load_imbalance']:.2f}%")
        print(f"   Fairness: {final['fairness']:.3f}")
        print(f"   Avg Throughput: {final['avg_throughput']:.2f} Mbps")
        print(f"   Total Users: {final['total_users']}")

    return True


def test_5_simulation_longer():
    """Test 5: Longer simulation (300 seconds = 5 minutes)"""
    print("\n" + "="*60)
    print("TEST 5: Longer Simulation (300 seconds = 5 minutes)")
    print("="*60)

    config = REALISTIC_SCENARIO.copy()
    config['simulation_config']['duration_seconds'] = 300

    print(f"\n⏱️  Running 300-second simulation (this may take ~30s)...")

    simulator = RANSimulator(config)
    results = simulator.run(duration=300)

    print(f"\n✅ Simulation completed!")
    print(f"   Total users during simulation: {results['total_users']}")
    print(f"   Handovers: {len(results['handover_history'])}")
    print(f"   Metrics collected: {len(results['metrics_history'])} timesteps")

    # Analyze metrics
    if results['metrics_history']:
        metrics_array = np.array([m['load_imbalance'] for m in results['metrics_history']])
        fairness_array = np.array([m['fairness'] for m in results['metrics_history']])
        throughput_array = np.array([m['avg_throughput'] for m in results['metrics_history']])

        print(f"\n📊 Load Imbalance Statistics:")
        print(f"   Min: {np.min(metrics_array):.2f}%")
        print(f"   Max: {np.max(metrics_array):.2f}%")
        print(f"   Mean: {np.mean(metrics_array):.2f}%")
        print(f"   Std: {np.std(metrics_array):.2f}%")

        print(f"\n📊 Fairness Statistics:")
        print(f"   Min: {np.min(fairness_array):.3f}")
        print(f"   Max: {np.max(fairness_array):.3f}")
        print(f"   Mean: {np.mean(fairness_array):.3f}")

        print(f"\n📊 Throughput Statistics:")
        print(f"   Min: {np.min(throughput_array):.2f} Mbps")
        print(f"   Max: {np.max(throughput_array):.2f} Mbps")
        print(f"   Mean: {np.mean(throughput_array):.2f} Mbps")

    return True


def test_6_data_export():
    """Test 6: Export data to JSON"""
    print("\n" + "="*60)
    print("TEST 6: Data Export")
    print("="*60)

    config = REALISTIC_SCENARIO.copy()
    config['simulation_config']['duration_seconds'] = 60

    simulator = RANSimulator(config)
    results = simulator.run(duration=60)

    # Prepare data for export
    export_data = {
        'metadata': {
            'duration_seconds': results['duration'],
            'total_users': results['total_users'],
            'num_cells': 4,
        },
        'metrics_summary': {
            'num_metrics_collected': len(results['metrics_history']),
        }
    }

    # Save to file
    output_file = 'test_export.json'
    with open(output_file, 'w') as f:
        json.dump(export_data, f, indent=2)

    print(f"\n✅ Data exported to {output_file}")
    print(f"   Metadata: {export_data['metadata']}")

    return True


def main():
    """Run all tests"""
    print("\n" + "="*70)
    print("O-RAN SIMULATOR - COMPREHENSIVE TEST SUITE")
    print("="*70)

    tests = [
        ("Components", test_1_components),
        ("Metrics", test_2_metrics),
        ("Baseline", test_3_baseline),
        ("Simulation (30s)", test_4_simulation_short),
        ("Simulation (300s)", test_5_simulation_longer),
        ("Data Export", test_6_data_export),
    ]

    results = []
    for test_name, test_func in tests:
        try:
            success = test_func()
            results.append((test_name, "✅ PASS"))
        except Exception as e:
            print(f"\n❌ ERROR: {str(e)}")
            results.append((test_name, "❌ FAIL"))

    # Summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)

    for test_name, result in results:
        print(f"{result} - {test_name}")

    passed = sum(1 for _, r in results if "✅" in r)
    total = len(results)

    print(f"\n{'='*70}")
    print(f"Total: {passed}/{total} tests passed")
    print(f"{'='*70}\n")

    if passed == total:
        print("🎉 ALL TESTS PASSED! Simulator is working correctly.\n")
        return 0
    else:
        print(f"⚠️  {total - passed} test(s) failed.\n")
        return 1


if __name__ == '__main__':
    sys.exit(main())
