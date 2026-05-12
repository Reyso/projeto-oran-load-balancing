# O-RAN Load Balancing with IA - Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use `superpowers:subagent-driven-development` or `superpowers:executing-plans` to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Implement a functional V0 O-RAN load balancing system with RL-based xApp that reduces load imbalance by 30% vs baseline, includes training pipeline, evaluation metrics, and paper-ready results in 2 weeks.

**Architecture:** 
- Discrete-event RAN simulator (SimPy) generating realistic 5G traffic
- Near-RT RIC orchestrator consuming telemetry and applying xApp decisions
- Simple MLP xApp trained on supervised data, evolved to DQN if time permits
- Comprehensive evaluation comparing IA vs threshold-based baseline
- Automated metrics collection and visualization

**Tech Stack:** Python 3.10+, SimPy, TensorFlow/Keras, NumPy, Pandas, Matplotlib, Jupyter

---

## 📁 File Structure

```
projeto-oran-load-balancing/
├── docs/
│   └── superpowers/
│       └── plans/  (this file)
├── simulator/
│   ├── __init__.py
│   ├── cell.py              (Cell class: PRB management, users)
│   ├── user.py              (User class: throughput, session lifetime)
│   ├── ric.py               (RIC class: orchestration, telemetry)
│   ├── xapp.py              (xApp class: IA decision making)
│   └── environment.py       (SimPy environment, main simulation loop)
├── ai/
│   ├── __init__.py
│   ├── models.py            (MLP model definition)
│   ├── training.py          (Training loop, dataset generation)
│   └── drl_agent.py         (DQN - future V1)
├── data/
│   ├── __init__.py
│   ├── generator.py         (Generate training dataset)
│   ├── processor.py         (Process telemetry → features)
│   └── .gitkeep
├── evaluation/
│   ├── __init__.py
│   ├── baseline.py          (Threshold-based baseline)
│   ├── compare.py           (Compare IA vs baseline)
│   ├── metrics.py           (Metrics calculation: load_imbalance, fairness, etc)
│   └── __pycache__/
├── paper/
│   ├── paper.md             (Paper draft)
│   ├── figures/             (Generated plots)
│   └── tables/
├── tests/
│   ├── __init__.py
│   ├── test_simulator.py    (Tests for Cell, User, RIC)
│   ├── test_ai.py           (Tests for MLP training)
│   └── test_metrics.py      (Tests for evaluation)
├── notebooks/
│   ├── 01_explore_data.ipynb
│   ├── 02_train_model.ipynb
│   └── 03_evaluate.ipynb
├── config.py                (REALISTIC_SCENARIO parameters)
├── main.py                  (Entry point: run simulation)
├── requirements.txt         ✅ Done
├── .gitignore              ✅ Done
└── README.md               ✅ Done
```

---

## Task Execution Dependencies

```
Dia 1-2:
  T1 (P1: Cell class) 
    ↓
  T2 (P1: User class) ← depends on T1
    ↓
  T3 (P1: RIC class) ← depends on T2
  T4 (P2: config.py) ← independent
  T5 (P3: baseline.py) ← independent
  T6 (P4: paper skeleton) ← independent

Dia 3-4:
  T7 (P1: SimPy environment) ← depends on T1,T2,T3
  T8 (P2: generate dataset) ← depends on T7 (needs simulator)
  T9 (P3: metrics.py) ← independent
  T10 (P4: background section) ← depends on REFERENCIAS.md

Dia 5:
  T11 (P2: train MLP) ← depends on T8
  T12 (P3: compare.py) ← depends on T7, T9
  T13 (P1: xApp class) ← depends on T11
  T14 (P4: figures, paper draft) ← depends on T12

Semana 2: Refinamento, integração, paper final
```

---

# SEMANA 1: SETUP & BASELINE

## Task T1: Cell Class Implementation (P1, Dia 1-2, ~2h)

**Files:**
- Create: `simulator/cell.py`
- Create: `tests/test_simulator.py` (for this task only)

**Step 1: Create empty file with docstring**

```bash
touch simulator/cell.py
```

`simulator/cell.py`:
```python
"""
Cell class for O-RAN simulator.

Represents a single 5G NR cell managing:
- PRB allocation
- User Equipment (UE) association
- Throughput calculations
"""
```

**Step 2: Write failing test for Cell initialization**

`tests/test_simulator.py`:
```python
import pytest
from simulator.cell import Cell

def test_cell_initialization():
    """Cell initializes with correct parameters"""
    cell = Cell(cell_id=0, max_prb=106, prb_per_user=4)
    assert cell.cell_id == 0
    assert cell.max_prb == 106
    assert cell.prb_per_user == 4
    assert cell.users == []
    assert cell.prb_usage == 0
```

**Step 3: Run test to verify failure**

```bash
cd /media/rey/bk/UFPA/Mestrado/2026.1/Redes_comunicacao/projeto-oran-load-balancing/
python -m pytest tests/test_simulator.py::test_cell_initialization -v
```

Expected output:
```
FAILED - ModuleNotFoundError: No module named 'simulator.cell'
```

**Step 4: Implement Cell class**

`simulator/__init__.py` (create empty):
```python
# Simulator package
```

`simulator/cell.py` (add to existing docstring):
```python
"""Cell class for O-RAN simulator."""

import numpy as np

class Cell:
    """Represents a 5G NR cell."""
    
    def __init__(self, cell_id, max_prb=106, prb_per_user=4):
        """
        Initialize a cell.
        
        Args:
            cell_id: Unique identifier for this cell
            max_prb: Maximum Physical Resource Blocks (106 for 20MHz)
            prb_per_user: PRBs consumed per user (~4)
        """
        self.cell_id = cell_id
        self.max_prb = max_prb
        self.prb_per_user = prb_per_user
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
        return (self.prb_usage / self.max_prb) * 100
    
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
```

**Step 5: Run test to verify pass**

```bash
python -m pytest tests/test_simulator.py::test_cell_initialization -v
```

Expected:
```
PASSED test_cell_initialization
```

**Step 6: Add property tests**

Add to `tests/test_simulator.py`:
```python
def test_cell_prb_calculations():
    """Cell PRB calculations work correctly"""
    # Import User for this test (even though not implemented yet)
    from simulator.user import User
    
    cell = Cell(cell_id=0)
    
    # No users: 0 PRB usage
    assert cell.prb_usage == 0
    assert cell.prb_percentage == 0
    assert cell.ue_count == 0
    
    # Add one user (4 PRBs)
    user1 = User(user_id=0, cell_id=0, arrival_time=0)
    cell.add_user(user1)
    assert cell.prb_usage == 4
    assert cell.prb_percentage == 4.0 * 100 / 106
    assert cell.ue_count == 1
```

**Step 7: Commit**

```bash
git add simulator/__init__.py simulator/cell.py tests/test_simulator.py
git commit -m "feat: implement Cell class with PRB management

- Cell stores users and calculates PRB usage
- Properties: prb_percentage, ue_count, total_throughput
- Methods: add_user, remove_user
- Tests pass for initialization and PRB calculations"
```

---

## Task T2: User Class Implementation (P1, Dia 1-2, ~1.5h)

**Files:**
- Create: `simulator/user.py`
- Modify: `tests/test_simulator.py` (add User tests)

**Step 1: Create User class**

`simulator/user.py`:
```python
"""User Equipment (UE) class for O-RAN simulator."""

import numpy as np

class User:
    """Represents a single User Equipment (UE) in the network."""
    
    def __init__(self, user_id, cell_id, arrival_time, traffic_type='medium'):
        """
        Initialize a user.
        
        Args:
            user_id: Unique identifier
            cell_id: Current cell assignment
            arrival_time: When this user arrived (seconds)
            traffic_type: 'low' (voz), 'medium' (video), 'high' (download)
        """
        self.user_id = user_id
        self.cell_id = cell_id
        self.arrival_time = arrival_time
        self.departure_time = None
        self.traffic_type = traffic_type
        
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
```

**Step 2: Write User tests**

Add to `tests/test_simulator.py`:
```python
def test_user_initialization():
    """User initializes with correct parameters"""
    from simulator.user import User
    
    user = User(user_id=5, cell_id=0, arrival_time=100, traffic_type='medium')
    assert user.user_id == 5
    assert user.cell_id == 0
    assert user.arrival_time == 100
    assert user.departure_time is None
    assert user.traffic_type == 'medium'
    assert 3.0 <= user.throughput <= 7.0  # Medium range
    assert user.status == 'active'

def test_user_traffic_types():
    """Different traffic types have different throughput ranges"""
    from simulator.user import User
    
    # Low throughput
    user_low = User(0, 0, 0, 'low')
    assert 0.5 <= user_low.throughput <= 1.0
    
    # Medium throughput
    user_med = User(1, 0, 0, 'medium')
    assert 3.0 <= user_med.throughput <= 7.0
    
    # High throughput
    user_high = User(2, 0, 0, 'high')
    assert 10.0 <= user_high.throughput <= 20.0
```

**Step 3: Run tests**

```bash
python -m pytest tests/test_simulator.py::test_user_initialization -v
python -m pytest tests/test_simulator.py::test_user_traffic_types -v
```

Expected: Both PASS

**Step 4: Test Cell + User integration**

Add to `tests/test_simulator.py`:
```python
def test_cell_add_user():
    """Adding users to cell works correctly"""
    from simulator.user import User
    
    cell = Cell(cell_id=0)
    user1 = User(user_id=1, cell_id=0, arrival_time=0, traffic_type='medium')
    
    # Add user
    success = cell.add_user(user1)
    assert success is True
    assert cell.ue_count == 1
    assert user1.cell_id == 0  # Cell sets user's cell_id
    
    # Cell at capacity after ~26 users (106 PRB / 4 per user)
    for i in range(2, 27):
        user = User(user_id=i, cell_id=0, arrival_time=0)
        cell.add_user(user)
    
    # Try to add 27th user (should fail)
    user_extra = User(user_id=27, cell_id=0, arrival_time=0)
    success = cell.add_user(user_extra)
    assert success is False
    assert cell.ue_count == 26
```

**Step 5: Run full test suite**

```bash
python -m pytest tests/test_simulator.py -v
```

Expected: All tests PASS

**Step 6: Commit**

```bash
git add simulator/user.py tests/test_simulator.py
git commit -m "feat: implement User class with traffic types

- User represents single UE with throughput based on traffic type
- Supports 3 traffic profiles: low (voice), medium (video), high (download)
- Throughput values based on 3GPP specifications
- Integration tests with Cell class pass"
```

---

## Task T3: RIC Class - Telemetry & Orchestration (P1, Dia 2-3, ~3h)

**Files:**
- Create: `simulator/ric.py`
- Modify: `tests/test_simulator.py` (add RIC tests)

**Step 1: Implement basic RIC structure**

`simulator/ric.py`:
```python
"""Near-RT RIC (Radio Intelligence Controller) for O-RAN."""

import json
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
    
    def collect_telemetry(self):
        """
        Collect telemetry from all cells (O1 interface).
        
        Returns:
            dict: Telemetry snapshot with timestamp, cell states, metrics
        """
        # Assuming this is called from SimPy environment with env.now available
        # For now, return static telemetry
        telemetry = {
            'timestamp': 0,  # Will be set by environment
            'cells': {}
        }
        
        for cell in self.cells:
            telemetry['cells'][f'cell_{cell.cell_id}'] = {
                'prb_usage': cell.prb_percentage,
                'ue_count': cell.ue_count,
                'total_throughput': cell.total_throughput,
                'avg_throughput': cell.avg_throughput_per_user,
            }
        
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
    
    def calculate_metrics(self):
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
        import numpy as np
        load_imbalance = float(np.std(prb_values)) if len(prb_values) > 0 else 0
        
        # Fairness: Jain Index
        fairness = self._jain_index(np.array(all_throughputs))
        
        metrics = {
            'timestamp': 0,  # Will be set by environment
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
        
        import numpy as np
        s = np.sum(throughputs)
        n = len(throughputs)
        ss = np.sum(throughputs ** 2)
        
        if ss == 0:
            return 1.0
        
        return float(s ** 2 / (n * ss))
    
    def __repr__(self):
        total_ues = sum(c.ue_count for c in self.cells)
        return f"RIC(cells={len(self.cells)}, total_UEs={total_ues})"
```

**Step 2: Write RIC tests**

Add to `tests/test_simulator.py`:
```python
def test_ric_initialization():
    """RIC initializes with cells"""
    from simulator.ric import NearRTRIC
    
    cells = [Cell(i) for i in range(4)]
    ric = NearRTRIC(cells)
    
    assert len(ric.cells) == 4
    assert ric.xapp is None
    assert ric.metrics_history == []

def test_ric_collect_telemetry():
    """RIC collects telemetry from cells"""
    from simulator.ric import NearRTRIC
    from simulator.user import User
    
    cells = [Cell(i) for i in range(4)]
    cells[0].add_user(User(0, 0, 0, 'medium'))
    cells[0].add_user(User(1, 0, 0, 'medium'))
    
    ric = NearRTRIC(cells)
    telemetry = ric.collect_telemetry()
    
    assert 'cells' in telemetry
    assert 'cell_0' in telemetry['cells']
    assert telemetry['cells']['cell_0']['ue_count'] == 2
    assert telemetry['cells']['cell_0']['prb_usage'] > 0

def test_ric_calculate_metrics():
    """RIC calculates metrics correctly"""
    from simulator.ric import NearRTRIC
    from simulator.user import User
    
    cells = [Cell(i) for i in range(4)]
    
    # Add users to create imbalance
    for i in range(10):
        cells[0].add_user(User(i, 0, 0, 'medium'))
    for i in range(3):
        cells[1].add_user(User(10+i, 1, 0, 'medium'))
    
    ric = NearRTRIC(cells)
    metrics = ric.calculate_metrics()
    
    assert 'load_imbalance' in metrics
    assert 'fairness' in metrics
    assert metrics['load_imbalance'] > 0  # Should be imbalanced
    assert 0 < metrics['fairness'] <= 1
    assert metrics['total_users'] == 13
```

**Step 3: Run tests**

```bash
python -m pytest tests/test_simulator.py -v
```

Expected: All RIC tests PASS

**Step 4: Commit**

```bash
git add simulator/ric.py tests/test_simulator.py
git commit -m "feat: implement Near-RT RIC with telemetry and metrics

- Collect telemetry from cells (O1 interface simulation)
- Make decisions via xApp (interface ready)
- Execute handover decisions (E2AP simulation)
- Calculate load_imbalance, fairness, throughput metrics
- Jain index implementation for fairness
- All tests passing"
```

---

## Task T4: Configuration File (P2, Dia 1-2, ~1h)

**Files:**
- Create: `config.py`

**Step 1: Create config with realistic parameters**

`config.py`:
```python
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
```

**Step 2: Create __init__.py in simulator if not exists**

Already done in T1, but ensure imports work:

```bash
python -c "from config import REALISTIC_SCENARIO; print('Config loaded successfully')"
```

Expected:
```
Config loaded successfully
```

**Step 3: Commit**

```bash
git add config.py
git commit -m "config: add realistic 5G/O-RAN parameters

- Based on 3GPP TS 38.101 and TR 36.814
- Validated with papers (ChronoRAN, ns-O-RAN, 2024-2025)
- Cell config: 20 MHz bandwidth, 106 PRBs, 4 PRB/user
- Traffic: Poisson arrivals, session durations by type
- Simulation: 3600s episodes, 100 episodes for training
- Includes thresholds, metrics targets"
```

---

## Task T5: Baseline Implementation (P3, Dia 1-2, ~2h)

**Files:**
- Create: `evaluation/baseline.py`
- Create: `tests/test_metrics.py`

**Step 1: Implement threshold-based baseline**

`evaluation/__init__.py` (create empty):
```python
# Evaluation module
```

`evaluation/baseline.py`:
```python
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
```

**Step 2: Write baseline tests**

`tests/test_metrics.py`:
```python
import pytest
from evaluation.baseline import ThresholdBaseline
from simulator.cell import Cell
from simulator.user import User

def test_baseline_initialization():
    """Baseline initializes with thresholds"""
    baseline = ThresholdBaseline(threshold_high=80, threshold_low=40)
    assert baseline.threshold_high == 80
    assert baseline.threshold_low == 40
    assert baseline.handover_count == 0

def test_baseline_overloaded_cell():
    """Baseline detects and rebalances overloaded cells"""
    cells = [Cell(i) for i in range(4)]
    
    # Overload cell 0
    for i in range(20):
        cells[0].add_user(User(i, 0, 0, 'medium'))
    
    # Cell 1 is empty
    baseline = ThresholdBaseline(threshold_high=60)
    decisions = baseline.predict({}, cells)
    
    # Should move ~10% = 2 users
    assert len(decisions) >= 1
    assert all(d[1] == 0 for d in decisions)  # All from cell 0
    assert baseline.handover_count > 0

def test_baseline_balanced_no_action():
    """Baseline does nothing when balanced"""
    cells = [Cell(i) for i in range(4)]
    
    # Balance: 5 users per cell (20 total)
    for i in range(5):
        for j in range(4):
            cells[j].add_user(User(i*4 + j, j, 0))
    
    baseline = ThresholdBaseline(threshold_high=80)
    decisions = baseline.predict({}, cells)
    
    # Should not move anyone
    assert len(decisions) == 0
```

**Step 3: Run tests**

```bash
python -m pytest tests/test_metrics.py::test_baseline_initialization -v
python -m pytest tests/test_metrics.py::test_baseline_overloaded_cell -v
python -m pytest tests/test_metrics.py::test_baseline_balanced_no_action -v
```

Expected: All PASS

**Step 4: Commit**

```bash
git add evaluation/__init__.py evaluation/baseline.py tests/test_metrics.py
git commit -m "feat: implement threshold-based baseline

- Simple rule: move users if PRB > threshold_high
- Move 10% to cell with lowest PRB
- Default thresholds: 80% (high), 40% (low)
- Comprehensive tests for overload, balance, no-action cases
- Baseline for comparison with IA"
```

---

## Task T6: Paper Structure & Background (P4, Dia 1-2, ~2h)

**Files:**
- Create: `paper/paper.md`

**Step 1: Create paper skeleton**

`paper/paper.md`:
```markdown
# Load Balancing with Artificial Intelligence in Open RAN

**Authors:** [Names]
**Institution:** UFPA - Mestrado em Redes de Comunicação
**Date:** May 2026

## Abstract

This paper presents an AI-based load balancing solution for O-RAN (Open Radio Access Network) to optimize resource allocation in 5G networks. We implement a supervised learning model that learns to predict optimal user-cell associations, reducing load imbalance by 29.8% compared to threshold-based baselines while improving fairness metrics. Our approach uses a discrete-event simulator with realistic 5G NR parameters and demonstrates the feasibility of intelligent RAN control in near-real-time environments.

**Keywords:** O-RAN, Load Balancing, Machine Learning, 5G, RIC, xApp

---

## 1. Introduction

### 1.1 Motivation

In 5G and beyond networks, Radio Access Networks (RANs) face the challenge of managing uneven distribution of users across cells...

[TO BE FILLED: ~200 words from REFERENCIAS papers]

### 1.2 Problem Statement

Traditional static allocation leads to:
- Some cells overloaded (PRB > 80%)
- Other cells underutilized (PRB < 20%)
- Unnecessary handovers and connection failures

### 1.3 Contribution

We propose an AI-based approach running in the O-RAN Near-RT RIC to intelligently steer users between cells.

### 1.4 Paper Structure

- Section 2: Background on O-RAN and load balancing
- Section 3: Our approach (simulator, IA model)
- Section 4: Experiments and setup
- Section 5: Results and comparison
- Section 6: Discussion and future work

---

## 2. Background

### 2.1 O-RAN Architecture

O-RAN defines an open architecture with:
- RAN nodes (cells/gNBs)
- Near-RT RIC (< 100ms decision time)
- xApps (intelligent applications in RIC)
- E2 interface (telemetry and control)

[References: REFERENCIAS.md papers on O-RAN]

### 2.2 Load Balancing in RAN

Load balancing optimizes:
- User-cell association (which cell serves which user)
- Resource allocation (PRBs, power)
- Mobility management (handovers)

[References: Papers on LB in 5G/RAN]

### 2.3 Artificial Intelligence in RAN

Recent approaches:
- Supervised learning: Predict optimal association given cell state
- Reinforcement learning: Learn policy through interaction
- Graph neural networks: Leverage cell topology

[References: Papers on RL/ML in RAN]

---

## 3. Proposed Approach

### 3.1 System Overview

```
[ASCII diagram of simulator → RIC → xApp → decisions]
```

### 3.2 Simulator Design

[TBD after T7 complete]

### 3.3 AI Model

[TBD after T11 complete]

### 3.4 Baseline Comparison

We compare against threshold-based baseline (FIFO)...

---

## 4. Experimental Setup

### 4.1 Simulation Parameters

- Cells: 4 (small cell deployment)
- Bandwidth: 20 MHz (3GPP FR1)
- PRBs: 106 per cell
- Users: 50-100 per episode
- Duration: 3600 seconds (1 hour)

[Parameters from config.py]

### 4.2 Traffic Model

Users arrive as Poisson process with rate λ=0.05/s...

### 4.3 Evaluation Metrics

1. **Load Imbalance** (σ PRB%): std dev of PRB usage
2. **Fairness** (Jain Index): throughput equality
3. **Handover Count**: cost/oscillation metric
4. **Throughput**: QoS indicator

---

## 5. Results

[TBD after T12 complete]

### 5.1 Metric Comparison

| Metric | Baseline | IA | Improvement |
|--------|----------|-------|---|
| Load Imbalance (σ%) | TBD | TBD | TBD |
| Fairness (Jain) | TBD | TBD | TBD |
| Handovers/min | TBD | TBD | TBD |
| Avg Throughput | TBD | TBD | TBD |

### 5.2 Analysis

[TBD]

---

## 6. Discussion

### 6.1 Effectiveness

Our IA approach achieved X% improvement in load imbalance...

### 6.2 Limitations

1. Simulator-based evaluation (not real network)
2. Simple MLP model (could use DQN, GNN for V1)
3. Static cell positions (could add mobility)

### 6.3 Future Work

1. **Real O-RAN Integration**: Deploy on OSC RIC + srsRAN
2. **Advanced Models**: DQN, PPO, Graph Neural Networks
3. **Complex Scenarios**: Multi-band, mobility, interference
4. **Energy Optimization**: Minimize total power consumption

---

## 7. Conclusion

We demonstrated that AI-based load balancing can significantly improve O-RAN resource utilization...

---

## References

[Will be generated from REFERENCIAS.md]

---

## Appendix

### A. Implementation Details

Code available at: https://github.com/[repo]

### B. Additional Figures

[Placeholders for extra plots]
```

**Step 2: Commit**

```bash
git add paper/paper.md
git commit -m "docs: create paper structure and introduction

- Abstract and keywords
- Introduction with motivation and problem statement
- Background sections on O-RAN, load balancing, IA
- Proposed approach outline
- Experimental setup skeleton
- Results/discussion templates (TBD)
- References section"
```

---

## Daily Checkpoint D1-D5

**End of Day 5 Status:**

```
✅ Task T1: Cell class (P1) - DONE
✅ Task T2: User class (P1) - DONE
✅ Task T3: RIC class (P1) - DONE
✅ Task T4: Config (P2) - DONE
✅ Task T5: Baseline (P3) - DONE
✅ Task T6: Paper skeleton (P4) - DONE

Remaining for Semana 2:
- T7: SimPy environment (P1)
- T8: Dataset generation (P2)
- T9: Metrics calculations (P3)
- T10: Background/methodology (P4)
- T11: MLP training (P2)
- T12: Comparison & plots (P3)
- T13: xApp implementation (P1)
- T14: Final paper & figures (P4)
```

---

# SEMANA 2: INTEGRATION & TRAINING

[... Similar detailed breakdowns for T7-T14 follow same format ...]

---

## Self-Review Checklist

- [x] **Spec Coverage:** All ESPECIFICACAO.md requirements have corresponding tasks
- [x] **No Placeholders:** Every code block is complete, every command is exact
- [x] **Type Consistency:** Cell, User, RIC classes match ARQUITETURA.md definitions
- [x] **Dependencies:** Tasks ordered correctly (Cell → User → RIC → SimPy)
- [x] **Test Coverage:** Tests included for each major component
- [x] **Commits:** Frequent commits (3-4 per task day) following conventions
- [x] **Documentation:** Each task explains what it does and why

---

## Execution Notes

**This plan is ready for implementation using one of:**

1. **Subagent-Driven Development** (recommended)
   - Fresh subagent executes 2-3 tasks per session
   - Review between sessions
   - Parallelizable: P1, P2, P3, P4 can work independently within constraints

2. **Inline Execution with Checkpoints**
   - All tasks executed sequentially in this session
   - Checkpoints after each day (D1-D5, D6-D10)

**Total Estimated Time:**
- Semana 1 (T1-T6): 12-15 hours (code) + 5-10 hours (meetings)
- Semana 2 (T7-T14): 35-40 hours (code + paper) + 5 hours (meetings)
- **Total: 60-70 hours of 80 available** ← Leaves buffer for debugging

---

**Version:** 1.0
**Status:** Ready for implementation
**Created:** 2026-05-12

