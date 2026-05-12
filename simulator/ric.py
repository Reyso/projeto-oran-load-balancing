"""Near-RT RIC (Radio Intelligence Controller) for O-RAN."""

import numpy as np
from collections import defaultdict


class NearRTRIC:
    """Near-Real-Time RIC for load balancing control."""

    def __init__(self, cells, xapp=None):
        """
        Initialize RIC.

        Args:
            cells: List of Cell objects to manage
            xapp: xApp instance for decision making (optional, can be set later)
        """
        self.cells = cells  # List[Cell]
        self.xapp = xapp    # xApp instance
        self.metrics_history = []  # Store all metrics over time
        self.telemetry_history = []  # Store all telemetry
        self.handover_history = []  # Store all handover decisions

    def collect_telemetry(self, timestamp=0):
        """
        Collect telemetry from all cells (O1 interface).

        Returns:
            dict: Telemetry snapshot with timestamp, cell states, metrics
        """
        telemetry = {
            'timestamp': timestamp,
            'cells': {}
        }

        for cell in self.cells:
            telemetry['cells'][f'cell_{cell.cell_id}'] = {
                'prb_usage': cell.prb_percentage,
                'ue_count': cell.ue_count,
                'total_throughput': cell.total_throughput,
                'avg_throughput': cell.avg_throughput_per_user,
            }

        self.telemetry_history.append(telemetry)
        return telemetry

    def make_decisions(self, telemetry):
        """
        Call xApp to make handover decisions.

        Args:
            telemetry: Telemetry snapshot

        Returns:
            list: List of (user_id, from_cell, to_cell) tuples
        """
        if self.xapp is None:
            return []  # No decisions if no xApp

        decisions = self.xapp.predict(telemetry, self.cells)
        return decisions

    def execute_decisions(self, decisions):
        """
        Execute handover decisions.

        Args:
            decisions: List of (user_id, from_cell, to_cell) tuples
        """
        for user_id, from_cell_id, to_cell_id in decisions:
            # Find user in source cell
            user = None
            for user_obj in self.cells[from_cell_id].users:
                if user_obj.user_id == user_id:
                    user = user_obj
                    break

            if user is None:
                continue  # User not found

            # Remove from source
            self.cells[from_cell_id].remove_user(user_id)

            # Add to destination
            success = self.cells[to_cell_id].add_user(user)
            if success:
                self.cells[from_cell_id].handover_count += 1
            else:
                # Handover failed - put user back
                self.cells[from_cell_id].add_user(user)
                self.cells[from_cell_id].failed_handovers += 1

            self.handover_history.append({
                'user_id': user_id,
                'from': from_cell_id,
                'to': to_cell_id,
                'success': success
            })

    def calculate_metrics(self, timestamp=0):
        """
        Calculate performance metrics from current state.

        Returns:
            dict: Metrics snapshot
        """
        prb_values = [c.prb_percentage for c in self.cells]
        all_throughputs = []

        for cell in self.cells:
            all_throughputs.extend([u.throughput for u in cell.users])

        # Load imbalance: standard deviation of PRB%
        load_imbalance = float(np.std(prb_values)) if len(prb_values) > 0 else 0

        # Fairness: Jain Index
        fairness = self._jain_index(np.array(all_throughputs))

        metrics = {
            'timestamp': timestamp,
            'load_imbalance': load_imbalance,
            'fairness': fairness,
            'avg_throughput': float(np.mean(all_throughputs)) if all_throughputs else 0,
            'min_throughput': float(np.min(all_throughputs)) if all_throughputs else 0,
            'max_throughput': float(np.max(all_throughputs)) if all_throughputs else 0,
            'prb_utilization': float(np.mean(prb_values)),
            'total_users': sum(c.ue_count for c in self.cells),
        }

        self.metrics_history.append(metrics)
        return metrics

    @staticmethod
    def _jain_index(throughputs):
        """Calculate Jain Fairness Index"""
        if len(throughputs) == 0:
            return 1.0

        s = np.sum(throughputs)
        n = len(throughputs)
        ss = np.sum(throughputs ** 2)

        if ss == 0:
            return 1.0

        return float(s ** 2 / (n * ss))

    def __repr__(self):
        total_ues = sum(c.ue_count for c in self.cells)
        return f"RIC(cells={len(self.cells)}, total_UEs={total_ues})"
