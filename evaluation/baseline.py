"""Threshold-based baseline for load balancing."""


class ThresholdBaseline:
    """
    Simple rule-based load balancing baseline.

    Rule: If any cell has PRB > threshold_high, move 10% of its users
    to the cell with lowest PRB.
    """

    def __init__(self, threshold_high=80, threshold_low=40):
        """
        Initialize baseline.

        Args:
            threshold_high: Move users if PRB% > this (default 80%)
            threshold_low: Candidate cells for receiving users (PRB% < this)
        """
        self.threshold_high = threshold_high
        self.threshold_low = threshold_low
        self.handover_count = 0

    def predict(self, telemetry, cells):
        """
        Make handover decisions based on thresholds.

        Args:
            telemetry: Current cell states
            cells: List of Cell objects

        Returns:
            list: [(user_id, from_cell, to_cell), ...]
        """
        decisions = []

        # Find overloaded cells
        overloaded = []
        for i, cell in enumerate(cells):
            if cell.prb_percentage > self.threshold_high:
                overloaded.append(i)

        # For each overloaded cell, move 10% of users to least loaded
        for from_cell_id in overloaded:
            from_cell = cells[from_cell_id]

            # Find cell with lowest PRB
            to_cell_id = min(range(len(cells)),
                           key=lambda i: cells[i].prb_percentage)

            if to_cell_id == from_cell_id:
                continue  # Can't move to same cell

            # Move 10% of users
            num_to_move = max(1, len(from_cell.users) // 10)

            for i in range(num_to_move):
                if i < len(from_cell.users):
                    user = from_cell.users[i]
                    decisions.append((user.user_id, from_cell_id, to_cell_id))
                    self.handover_count += 1

        return decisions

    def __repr__(self):
        return f"ThresholdBaseline(high={self.threshold_high}%, low={self.threshold_low}%)"
