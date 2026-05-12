"""Tests for simulator components."""

import pytest
import sys
sys.path.insert(0, '/media/rey/bk/UFPA/Mestrado/2026.1/Redes_comunicacao/projeto-oran-load-balancing')

from simulator.cell import Cell
from simulator.user import User
from simulator.ric import NearRTRIC


def test_cell_initialization():
    """Cell initializes correctly."""
    cell = Cell(cell_id=0, max_prb=106, prb_per_user=4)
    assert cell.cell_id == 0
    assert cell.max_prb == 106
    assert cell.prb_per_user == 4
    assert cell.users == []
    assert cell.prb_usage == 0
    assert cell.ue_count == 0


def test_cell_prb_calculations():
    """Cell PRB calculations are correct."""
    cell = Cell(cell_id=0, max_prb=106, prb_per_user=4)

    # Add users and check PRB usage
    user1 = User(user_id=0, cell_id=0, arrival_time=0, traffic_type='medium')
    cell.add_user(user1)

    assert cell.prb_usage == 4
    assert cell.prb_percentage == pytest.approx(4.0 * 100 / 106, rel=0.01)
    assert cell.ue_count == 1


def test_user_initialization():
    """User initializes correctly."""
    user = User(user_id=5, cell_id=0, arrival_time=100, traffic_type='medium')
    assert user.user_id == 5
    assert user.cell_id == 0
    assert user.arrival_time == 100
    assert user.departure_time is None
    assert user.traffic_type == 'medium'
    assert 3.0 <= user.throughput <= 7.0
    assert user.status == 'active'


def test_user_traffic_types():
    """Different traffic types have correct throughput ranges."""
    user_low = User(0, 0, 0, 'low')
    assert 0.5 <= user_low.throughput <= 1.0

    user_med = User(1, 0, 0, 'medium')
    assert 3.0 <= user_med.throughput <= 7.0

    user_high = User(2, 0, 0, 'high')
    assert 10.0 <= user_high.throughput <= 20.0


def test_cell_add_remove_user():
    """Adding and removing users works correctly."""
    cell = Cell(cell_id=0, max_prb=106, prb_per_user=4)
    user = User(user_id=1, cell_id=0, arrival_time=0, traffic_type='medium')

    # Add user
    success = cell.add_user(user)
    assert success is True
    assert cell.ue_count == 1

    # Remove user
    cell.remove_user(1)
    assert cell.ue_count == 0


def test_cell_capacity():
    """Cell respects maximum capacity."""
    cell = Cell(cell_id=0, max_prb=106, prb_per_user=4)

    # Add 26 users (max capacity)
    for i in range(26):
        user = User(user_id=i, cell_id=0, arrival_time=0)
        success = cell.add_user(user)
        assert success is True

    assert cell.ue_count == 26

    # 27th user should fail
    user_extra = User(user_id=26, cell_id=0, arrival_time=0)
    success = cell.add_user(user_extra)
    assert success is False
    assert cell.ue_count == 26


def test_ric_initialization():
    """RIC initializes with cells."""
    cells = [Cell(i) for i in range(4)]
    ric = NearRTRIC(cells)

    assert len(ric.cells) == 4
    assert ric.xapp is None
    assert ric.metrics_history == []


def test_ric_telemetry_collection():
    """RIC collects telemetry correctly."""
    cells = [Cell(i) for i in range(4)]
    cells[0].add_user(User(0, 0, 0, 'medium'))
    cells[0].add_user(User(1, 0, 0, 'medium'))

    ric = NearRTRIC(cells)
    telemetry = ric.collect_telemetry(timestamp=100)

    assert 'cells' in telemetry
    assert 'cell_0' in telemetry['cells']
    assert telemetry['cells']['cell_0']['ue_count'] == 2
    assert telemetry['timestamp'] == 100


def test_ric_metrics_calculation():
    """RIC calculates metrics correctly."""
    cells = [Cell(i) for i in range(4)]

    # Create imbalance: 10 users in cell 0, 3 in cell 1
    for i in range(10):
        cells[0].add_user(User(i, 0, 0, 'medium'))
    for i in range(3):
        cells[1].add_user(User(10+i, 1, 0, 'medium'))

    ric = NearRTRIC(cells)
    metrics = ric.calculate_metrics(timestamp=200)

    assert 'load_imbalance' in metrics
    assert 'fairness' in metrics
    assert metrics['load_imbalance'] > 0
    assert 0 < metrics['fairness'] <= 1
    assert metrics['total_users'] == 13
    assert metrics['timestamp'] == 200


def test_jain_index_fair():
    """Jain index is 1.0 for perfectly fair throughput."""
    cells = [Cell(i) for i in range(4)]

    # Add users with same throughput
    for i in range(4):
        user = User(i, i, 0, 'medium')
        user.throughput = 5.0  # Same for all
        cells[i].add_user(user)

    ric = NearRTRIC(cells)
    metrics = ric.calculate_metrics()

    assert metrics['fairness'] == pytest.approx(1.0, rel=0.001)


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
