"""
Cell class for O-RAN simulator.

Represents a single 5G NR cell managing:
- PRB allocation
- User Equipment (UE) association
- Throughput calculations
"""

import numpy as np


class Cell:
    """Represents a 5G NR cell."""

    def __init__(self, cell_id, max_prb=106, prb_per_user=4, x=0, y=0):
        """
        Initialize a cell.

        Args:
            cell_id: Unique identifier for this cell
            max_prb: Maximum Physical Resource Blocks (106 for 20MHz)
            prb_per_user: PRBs consumed per user (~4)
            x: X coordinate (meters)
            y: Y coordinate (meters)
        """
        self.cell_id = cell_id
        self.max_prb = max_prb
        self.prb_per_user = prb_per_user
        self.x = x
        self.y = y
        self.users = []  # List of User objects
        self.handover_count = 0
        self.failed_handovers = 0

    @property
    def prb_usage(self):
        """Total PRBs currently used"""
        return len(self.users) * self.prb_per_user

    @property
    def prb_percentage(self):
        """PRB usage as percentage (0-100)"""
        return (self.prb_usage / self.max_prb) * 100 if self.max_prb > 0 else 0

    @property
    def ue_count(self):
        """Number of active users in this cell"""
        return len(self.users)

    @property
    def total_throughput(self):
        """Sum of all users' throughput (Mbps)"""
        return sum(u.throughput for u in self.users) if self.users else 0

    @property
    def avg_throughput_per_user(self):
        """Average throughput per user"""
        if len(self.users) == 0:
            return 0
        return self.total_throughput / len(self.users)

    @property
    def load_imbalance(self):
        """Deviation from ideal 50% PRB"""
        ideal = 50
        return abs(self.prb_percentage - ideal)

    def add_user(self, user):
        """Add user if space available. Returns True if success"""
        if self.prb_usage + self.prb_per_user <= self.max_prb:
            self.users.append(user)
            user.cell_id = self.cell_id
            return True
        return False

    def remove_user(self, user_id):
        """Remove user by ID (handover or departure)"""
        self.users = [u for u in self.users if u.user_id != user_id]

    def __repr__(self):
        return f"Cell({self.cell_id}, PRB={self.prb_percentage:.1f}%, UEs={self.ue_count})"
