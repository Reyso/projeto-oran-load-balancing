"""
Plotting utilities for O-RAN simulator visualization.

Visualizes network topology, cell coverage, and user distributions.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from simulator.scenario import get_scenario_bounds


def plot_scenario_overview(cells, title="O-RAN Scenario Overview"):
    """
    Plot the geographic layout of cells and coverage areas.

    Args:
        cells: List of Cell objects with x, y positions
        title: Plot title
    """
    fig, ax = plt.subplots(figsize=(10, 10))

    # Get scenario bounds
    x_min, x_max, y_min, y_max = get_scenario_bounds()

    # Draw coverage circles around each cell (200m radius for visualization)
    coverage_radius = 200
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']

    for i, cell in enumerate(cells):
        # Coverage circle
        circle = patches.Circle((cell.x, cell.y), coverage_radius,
                               fill=False, edgecolor=colors[i], linestyle='--',
                               linewidth=1.5, alpha=0.3, label=f'Cell {cell.cell_id}')
        ax.add_patch(circle)

        # Cell center (base station)
        ax.plot(cell.x, cell.y, marker='s', markersize=15, color=colors[i],
               markeredgecolor='black', markeredgewidth=2, zorder=10)
        ax.text(cell.x, cell.y + 40, f'Cell {cell.cell_id}\n({int(cell.x)}, {int(cell.y)})',
               ha='center', fontsize=10, fontweight='bold')

    # Set limits and labels
    ax.set_xlim(x_min, x_max)
    ax.set_ylim(y_min, y_max)
    ax.set_xlabel('X (meters)', fontsize=12)
    ax.set_ylabel('Y (meters)', fontsize=12)
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    ax.set_aspect('equal')

    plt.tight_layout()
    return fig, ax


def plot_network_state(cells, users_by_cell, timestamp=0):
    """
    Plot current network state with cells and user positions.

    Args:
        cells: List of Cell objects
        users_by_cell: Dict mapping cell_id -> list of User objects
        timestamp: Current time in simulation
    """
    fig, ax = plt.subplots(figsize=(12, 12))

    x_min, x_max, y_min, y_max = get_scenario_bounds()
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']

    # Draw cells and coverage
    for i, cell in enumerate(cells):
        # Coverage
        circle = patches.Circle((cell.x, cell.y), 200,
                               fill=True, facecolor=colors[i], alpha=0.1,
                               edgecolor=colors[i], linestyle='--', linewidth=1.5)
        ax.add_patch(circle)

        # Cell
        ax.plot(cell.x, cell.y, marker='s', markersize=15, color=colors[i],
               markeredgecolor='black', markeredgewidth=2, zorder=10)

    # Draw users
    for cell in cells:
        users = users_by_cell.get(cell.cell_id, [])
        if users:
            user_x = [u.x for u in users]
            user_y = [u.y for u in users]
            ax.scatter(user_x, user_y, s=60, c=colors[cell.cell_id],
                      alpha=0.6, edgecolors='black', linewidth=0.5)

    # Legend with cell stats
    legend_text = []
    for cell in cells:
        users = users_by_cell.get(cell.cell_id, [])
        prb_pct = (len(users) * 4 / 106) * 100
        legend_text.append(f'Cell {cell.cell_id}: {len(users)} UEs ({prb_pct:.1f}% PRB)')

    ax.text(x_min + 20, y_max - 30, '\n'.join(legend_text),
           fontsize=11, bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8),
           verticalalignment='top')

    ax.set_xlim(x_min, x_max)
    ax.set_ylim(y_min, y_max)
    ax.set_xlabel('X (meters)', fontsize=12)
    ax.set_ylabel('Y (meters)', fontsize=12)
    ax.set_title(f'Network State at t={timestamp}s', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    ax.set_aspect('equal')

    plt.tight_layout()
    return fig, ax


def plot_metrics_over_time(metrics_history):
    """
    Plot key metrics evolution over time.

    Args:
        metrics_history: List of metric dicts with timestamp, load_imbalance, fairness, etc.
    """
    if not metrics_history:
        print("No metrics to plot")
        return

    timestamps = [m['timestamp'] for m in metrics_history]
    load_imbalance = [m['load_imbalance'] for m in metrics_history]
    fairness = [m['fairness'] for m in metrics_history]
    throughput = [m['avg_throughput'] for m in metrics_history]

    fig, axes = plt.subplots(3, 1, figsize=(14, 10))

    # Load Imbalance
    axes[0].plot(timestamps, load_imbalance, linewidth=2, color='#FF6B6B', marker='o', markersize=3)
    axes[0].axhline(y=15, color='green', linestyle='--', label='Good threshold (15%)')
    axes[0].set_ylabel('Load Imbalance (σ%)', fontsize=11)
    axes[0].set_title('Load Imbalance Over Time', fontsize=12, fontweight='bold')
    axes[0].grid(True, alpha=0.3)
    axes[0].legend()

    # Fairness (Jain Index)
    axes[1].plot(timestamps, fairness, linewidth=2, color='#4ECDC4', marker='o', markersize=3)
    axes[1].axhline(y=0.9, color='green', linestyle='--', label='Target (0.90)')
    axes[1].set_ylabel('Fairness (Jain Index)', fontsize=11)
    axes[1].set_title('Fairness Over Time', fontsize=12, fontweight='bold')
    axes[1].set_ylim([0.5, 1.05])
    axes[1].grid(True, alpha=0.3)
    axes[1].legend()

    # Throughput
    axes[2].plot(timestamps, throughput, linewidth=2, color='#45B7D1', marker='o', markersize=3)
    axes[2].set_xlabel('Time (seconds)', fontsize=11)
    axes[2].set_ylabel('Avg Throughput (Mbps)', fontsize=11)
    axes[2].set_title('Average Throughput Over Time', fontsize=12, fontweight='bold')
    axes[2].grid(True, alpha=0.3)

    plt.tight_layout()
    return fig
