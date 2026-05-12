"""
Realistic 5G/O-RAN simulation parameters.

Based on:
- 3GPP TS 38.101 (NR specifications)
- 3GPP TR 36.814 (Traffic models)
- Papers: ChronoRAN, ns-O-RAN, Load Balancing surveys (2024-2025)
"""

REALISTIC_SCENARIO = {
    'num_cells': 4,

    'cell_config': {
        # 5G NR FR1 (< 6 GHz)
        'bandwidth_mhz': 20,
        'num_prb': 106,  # 20 MHz = 106 PRBs (3GPP TS 38.101)
        'prb_per_user': 4,  # ~4 PRBs per user (typical)
        'max_users_per_cell': 26,  # 106 / 4

        # Throughput (Mbps) by traffic type
        'throughput_ranges': {
            'low_demand': (0.5, 1.0),      # Voice/chat
            'medium_demand': (3.0, 7.0),   # Video streaming
            'high_demand': (10.0, 20.0),   # Downloads/file transfer
        },

        # Delays
        'processing_delay_ms': 4,  # RIC processing
        'transmission_delay_ms': 8,  # Frame transmission
    },

    'traffic_config': {
        # Poisson arrival (3GPP TR 36.814)
        'user_arrival_rate': 0.05,  # ~1 user per 20s on average

        # Session duration by type (Gaussian)
        'session_duration': {
            'low_demand': {
                'mean_seconds': 120,    # 2 minutes
                'std_seconds': 30,
            },
            'medium_demand': {
                'mean_seconds': 300,    # 5 minutes
                'std_seconds': 60,
            },
            'high_demand': {
                'mean_seconds': 60,     # 1 minute
                'std_seconds': 15,
            }
        },

        # Traffic mix (% of arrivals)
        'traffic_mix': {
            'low_demand': 0.3,      # 30% voice
            'medium_demand': 0.5,   # 50% video
            'high_demand': 0.2,     # 20% downloads
        },
    },

    'simulation_config': {
        'duration_seconds': 3600,   # 1 hour per episode
        'timestep_seconds': 1,      # Collect data every 1s
        'control_interval_seconds': 1,  # RIC decide every 1s
        'num_episodes': 100,        # 100 episodes for dataset
    },

    # Load balancing thresholds
    'lb_config': {
        'prb_threshold_high': 80,   # If > 80%, consider moving users
        'prb_threshold_low': 40,    # If < 40%, can accept users
        'handover_hysteresis_db': 3,  # Avoid oscillation
        'min_time_before_rehandover_ms': 500,
    },

    # Metrics targets
    'metrics_targets': {
        'load_imbalance_good': 15,      # σ < 15% is "well balanced"
        'load_imbalance_bad': 25,       # σ > 25% is "imbalanced"
        'fairness_target': 0.9,         # Jain index > 0.9
        'max_handover_per_minute': 10,
    }
}


# Quick access for simulation setup
def get_scenario_config():
    """Return the realistic scenario configuration."""
    return REALISTIC_SCENARIO


# Utility functions
def get_num_cells():
    return REALISTIC_SCENARIO['num_cells']

def get_max_users_per_cell():
    return REALISTIC_SCENARIO['cell_config']['max_users_per_cell']

def get_simulation_duration():
    return REALISTIC_SCENARIO['simulation_config']['duration_seconds']

def get_num_episodes():
    return REALISTIC_SCENARIO['simulation_config']['num_episodes']
