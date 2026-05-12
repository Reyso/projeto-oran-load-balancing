"""
Spatial scenario definitions for O-RAN simulator.

Defines realistic geographic layouts for cells and user distributions.
"""

import numpy as np
from .cell import Cell


def create_urban_scenario():
    """
    Create a realistic urban scenario with 4 cells in a 500m x 500m area.

    Layout (approximate):
    - Cell 0: Northwest (0, 500)
    - Cell 1: Northeast (500, 500)
    - Cell 2: Southwest (0, 0)
    - Cell 3: Southeast (500, 0)

    Returns:
        list: 4 Cell objects with geographic positions
    """
    cells = [
        Cell(cell_id=0, max_prb=106, prb_per_user=4, x=0, y=500),      # NW
        Cell(cell_id=1, max_prb=106, prb_per_user=4, x=500, y=500),    # NE
        Cell(cell_id=2, max_prb=106, prb_per_user=4, x=0, y=0),        # SW
        Cell(cell_id=3, max_prb=106, prb_per_user=4, x=500, y=0),      # SE
    ]
    return cells


def get_random_user_position(cell, radius=150):
    """
    Generate a random user position around a cell.

    Users are uniformly distributed within a radius of the cell (e.g., 150m).

    Args:
        cell: Cell object with x, y position
        radius: Max distance from cell center (meters)

    Returns:
        tuple: (x, y) position in meters
    """
    angle = np.random.uniform(0, 2 * np.pi)
    distance = np.random.uniform(0, radius)
    x = cell.x + distance * np.cos(angle)
    y = cell.y + distance * np.sin(angle)
    return x, y


def get_scenario_bounds():
    """Return the geographic bounds of the scenario (x_min, x_max, y_min, y_max)"""
    return (-100, 600, -100, 600)
