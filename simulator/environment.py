"""SimPy environment for O-RAN load balancing simulation."""

import simpy
import numpy as np
from .cell import Cell
from .user import User
from .ric import NearRTRIC
from .xapp import LoadBalancerxApp


class RANSimulator:
    """Discrete-event RAN simulator using SimPy."""

    def __init__(self, config):
        """
        Initialize simulator.

        Args:
            config: Configuration dictionary from config.py
        """
        self.config = config
        self.env = simpy.Environment()

        # Create cells
        self.cells = [
            Cell(
                cell_id=i,
                max_prb=config['cell_config']['num_prb'],
                prb_per_user=config['cell_config']['prb_per_user']
            )
            for i in range(config['num_cells'])
        ]

        # Create xApp and RIC
        self.xapp = LoadBalancerxApp()
        self.ric = NearRTRIC(self.cells, xapp=self.xapp)

        # User management
        self.users = {}
        self.user_counter = 0

        # Statistics
        self.events_log = []

    def user_arrival_process(self):
        """Poisson user arrival process."""
        while True:
            # Exponential inter-arrival time
            arrival_rate = self.config['traffic_config']['user_arrival_rate']
            inter_arrival = np.random.exponential(1.0 / arrival_rate)
            yield self.env.timeout(inter_arrival)

            # New user arrives in random cell
            traffic_type = np.random.choice(
                ['low', 'medium', 'high'],
                p=[0.3, 0.5, 0.2]
            )
            cell = np.random.choice(self.cells)

            user = User(
                user_id=self.user_counter,
                cell_id=cell.cell_id,
                arrival_time=self.env.now,
                traffic_type=traffic_type
            )

            if cell.add_user(user):
                self.users[self.user_counter] = user
                self.env.process(self.user_session_process(self.user_counter))
                self.user_counter += 1
                self.events_log.append({
                    'time': self.env.now,
                    'event': 'user_arrived',
                    'user_id': user.user_id,
                    'cell_id': cell.cell_id
                })

    def user_session_process(self, user_id):
        """Simulate user session lifetime."""
        user = self.users[user_id]

        # Session duration based on traffic type
        traffic_config = self.config['traffic_config']['session_duration']
        traffic_duration = traffic_config.get(f'{user.traffic_type}_demand', {})

        duration = np.random.normal(
            traffic_duration.get('mean_seconds', 300),
            traffic_duration.get('std_seconds', 60)
        )
        duration = max(30, duration)  # Minimum 30 seconds

        yield self.env.timeout(duration)

        # User leaves
        current_cell = self.cells[user.cell_id]
        current_cell.remove_user(user_id)
        user.departure_time = self.env.now

        self.events_log.append({
            'time': self.env.now,
            'event': 'user_departed',
            'user_id': user_id,
            'cell_id': user.cell_id,
            'duration': user.departure_time - user.arrival_time
        })

    def control_loop(self):
        """Main control loop: collect telemetry, make decisions, execute."""
        while True:
            control_interval = self.config['simulation_config']['control_interval_seconds']
            yield self.env.timeout(control_interval)

            # 1. Collect telemetry
            telemetry = self.ric.collect_telemetry(timestamp=self.env.now)

            # 2. Make decisions
            decisions = self.ric.make_decisions(telemetry)

            # 3. Execute decisions
            self.ric.execute_decisions(decisions)

            # 4. Calculate metrics
            metrics = self.ric.calculate_metrics(timestamp=self.env.now)

            self.events_log.append({
                'time': self.env.now,
                'event': 'control_step',
                'decisions': len(decisions),
                'metrics': metrics
            })

    def run(self, duration=None):
        """
        Run the simulation.

        Args:
            duration: Simulation duration in seconds (default from config)

        Returns:
            dict: Simulation results
        """
        if duration is None:
            duration = self.config['simulation_config']['duration_seconds']

        # Start processes
        self.env.process(self.user_arrival_process())
        self.env.process(self.control_loop())

        # Run simulation
        self.env.run(until=duration)

        # Compile results
        results = {
            'duration': duration,
            'total_users': len(self.users),
            'metrics_history': self.ric.metrics_history,
            'telemetry_history': self.ric.telemetry_history,
            'handover_history': self.ric.handover_history,
            'events_log': self.events_log,
        }

        return results

    def get_final_metrics(self):
        """Get final metrics from last timestep."""
        if self.ric.metrics_history:
            return self.ric.metrics_history[-1]
        return None

    def __repr__(self):
        return f"RANSimulator(cells={len(self.cells)}, duration={self.config['simulation_config']['duration_seconds']}s)"
