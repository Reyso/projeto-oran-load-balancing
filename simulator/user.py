"""User Equipment (UE) class for O-RAN simulator."""

import numpy as np


class User:
    """Represents a single User Equipment (UE) in the network."""

    def __init__(self, user_id, cell_id, arrival_time, traffic_type='medium', x=0, y=0):
        """
        Initialize a user.

        Args:
            user_id: Unique identifier
            cell_id: Current cell assignment
            arrival_time: When this user arrived (seconds)
            traffic_type: 'low' (voz), 'medium' (video), 'high' (download)
            x: X coordinate (meters)
            y: Y coordinate (meters)
        """
        self.user_id = user_id
        self.cell_id = cell_id
        self.arrival_time = arrival_time
        self.departure_time = None
        self.traffic_type = traffic_type
        self.x = x
        self.y = y

        # Throughput based on traffic type (Mbps)
        throughput_ranges = {
            'low': (0.5, 1.0),      # Voice/chat
            'medium': (3.0, 7.0),   # Video streaming
            'high': (10.0, 20.0),   # Downloads
        }

        low, high = throughput_ranges.get(traffic_type, (0.5, 20.0))
        self.throughput = np.random.uniform(low, high)
        self.status = 'active'

    def __repr__(self):
        return f"User({self.user_id}, cell={self.cell_id}, {self.traffic_type}, {self.throughput:.2f}Mbps)"
