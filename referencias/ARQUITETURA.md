# Arquitetura Detalhada do Sistema

---

## 1. Componentes Principais

### 1.1 Cell (Célula Base)

```python
class Cell:
    """Representa uma célula 5G"""
    
    def __init__(self, cell_id, max_prb=106, prb_per_user=4):
        self.cell_id = cell_id
        self.max_prb = max_prb                  # 106 PRBs para 20 MHz
        self.prb_per_user = prb_per_user        # Cada user = ~4 PRBs
        self.users = []                         # Lista de User objects
        
    @property
    def prb_usage(self):
        """Retorna PRBs usados"""
        return len(self.users) * self.prb_per_user
    
    @property
    def prb_percentage(self):
        """Retorna % de PRB (0-100)"""
        return (self.prb_usage / self.max_prb) * 100
    
    @property
    def ue_count(self):
        """Número de usuários ativos"""
        return len(self.users)
    
    @property
    def total_throughput(self):
        """Throughput total da célula (Mbps)"""
        return sum(u.throughput for u in self.users)
    
    def add_user(self, user):
        """Adiciona user se houver espaço"""
        if self.prb_usage + self.prb_per_user <= self.max_prb:
            self.users.append(user)
            return True
        return False
    
    def remove_user(self, user_id):
        """Remove user (por handover ou saída)"""
        self.users = [u for u in self.users if u.user_id != user_id]
```

**Responsabilidade:** Manter estado da célula (usuários, PRB, throughput)

---

### 1.2 User (Equipamento de Usuário)

```python
class User:
    """Representa um User Equipment (UE)"""
    
    def __init__(self, user_id, cell_id, arrival_time, traffic_type='medium'):
        self.user_id = user_id
        self.cell_id = cell_id                  # Célula atual
        self.arrival_time = arrival_time
        self.departure_time = None
        self.traffic_type = traffic_type        # 'low', 'medium', 'high'
        
        # Throughput por tipo de tráfego
        throughput_map = {
            'low': (0.5, 1.0),                  # Voz/chat: 0.5-1 Mbps
            'medium': (3.0, 7.0),               # Video: 3-7 Mbps
            'high': (10.0, 20.0)                # Download: 10-20 Mbps
        }
        low, high = throughput_map[traffic_type]
        self.throughput = np.random.uniform(low, high)
```

**Responsabilidade:** Representar um user com seus parâmetros

---

### 1.3 RIC (Radio Intelligence Controller)

```python
class NearRTRIC:
    """Near-Real-Time RIC (< 100ms latência)"""
    
    def __init__(self, cells, xapp):
        self.cells = cells                      # Referência às 4 células
        self.xapp = xapp                        # Instância do xApp
        self.metrics_history = []
        
    def collect_telemetry(self):
        """Coleta dados das células (O1 interface simulada)"""
        telemetry = {
            'timestamp': self.env.now,
            'cells': {
                f'cell_{c.cell_id}': {
                    'prb_usage': c.prb_percentage,
                    'ue_count': c.ue_count,
                    'total_throughput': c.total_throughput,
                }
                for c in self.cells
            }
        }
        return telemetry
    
    def make_decisions(self, telemetry):
        """Chama xApp para tomar decisões"""
        decisions = self.xapp.predict(telemetry)
        return decisions
    
    def execute_decisions(self, decisions):
        """Executa handovers (E2AP simulado)"""
        for user_id, from_cell, to_cell in decisions:
            user = find_user_by_id(user_id, self.cells)
            self.cells[from_cell].remove_user(user_id)
            self.cells[to_cell].add_user(user)
            
    def calculate_metrics(self):
        """Calcula métricas do estado atual"""
        prb_values = [c.prb_percentage for c in self.cells]
        metrics = {
            'load_imbalance': np.std(prb_values),           # Std dev PRB%
            'avg_throughput': np.mean([c.total_throughput for c in self.cells]),
            'fairness': jain_index([c.total_throughput for c in self.cells]),
            'timestamp': self.env.now,
        }
        self.metrics_history.append(metrics)
        return metrics
```

**Responsabilidade:** Orquestrar coleta, decisão e execução

---

### 1.4 xApp (Agente IA) — CORE

```python
class LoadBalancerxApp:
    """xApp para Load Balancing com IA"""
    
    def __init__(self, model):
        self.model = model                      # MLP ou DQN
        
    def predict(self, telemetry):
        """
        Recebe telemetria, retorna decisões de handover
        
        Input:
        {
            'cells': {
                'cell_0': {'prb_usage': 75.5, 'ue_count': 23, ...},
                'cell_1': {'prb_usage': 45.2, 'ue_count': 12, ...},
                ...
            }
        }
        
        Output:
        [
            (user_id=5, from_cell=0, to_cell=3),
            (user_id=12, from_cell=2, to_cell=1),
            ...
        ]
        """
        
        # Extrai features
        features = self._extract_features(telemetry)
        
        # Prediz com IA
        actions = self.model.predict(features)
        
        # Interpreta ações em handovers concretos
        handovers = self._interpret_actions(actions, telemetry)
        
        return handovers
    
    def _extract_features(self, telemetry):
        """Converte telemetria em features para IA"""
        features = []
        
        # PRB de cada célula
        for i in range(4):
            features.append(telemetry['cells'][f'cell_{i}']['prb_usage'])
        
        # UE count de cada célula
        for i in range(4):
            features.append(telemetry['cells'][f'cell_{i}']['ue_count'])
        
        return np.array(features)
    
    def _interpret_actions(self, actions, telemetry):
        """Converte predições em handovers reais"""
        handovers = []
        
        # Se célula está muito carregada (PRB > 80%)
        # e outra célula tem espaço (PRB < 40%)
        # → sugere handover de alguns usuários
        
        overloaded = []
        underutilized = []
        
        for i in range(4):
            prb = telemetry['cells'][f'cell_{i}']['prb_usage']
            if prb > 80:
                overloaded.append(i)
            elif prb < 40:
                underutilized.append(i)
        
        # Usa IA para decidir quais usuários mover
        # (simplificado: pode usar model prediction aqui)
        
        return handovers
```

**Responsabilidade:** Tomar decisões de load balancing baseado em IA

---

## 2. Fluxo de Simulação (SimPy)

```python
class RANSimulator:
    """Simulador de RAN com SimPy"""
    
    def __init__(self, config):
        self.env = simpy.Environment()
        self.cells = [Cell(i) for i in range(config['num_cells'])]
        self.ric = NearRTRIC(self.cells, xapp)
        self.users = {}
        
    def user_arrival_process(self):
        """Gera chegada de usuários (Poisson)"""
        while True:
            # Inter-arrival time: Poisson com mean 20s
            inter_arrival = np.random.exponential(20)
            yield self.env.timeout(inter_arrival)
            
            # Novo user chega
            traffic_type = np.random.choice(['low', 'medium', 'high'], 
                                           p=[0.3, 0.5, 0.2])
            cell = np.random.choice(self.cells)
            user = User(self.user_counter, cell.cell_id, self.env.now, traffic_type)
            cell.add_user(user)
            self.user_counter += 1
    
    def user_session_process(self, user_id):
        """Simula duração da sessão do user"""
        duration_map = {
            'low': np.random.normal(120, 30),       # 2 min ± 30s
            'medium': np.random.normal(300, 60),    # 5 min ± 60s
            'high': np.random.normal(60, 15),       # 1 min ± 15s
        }
        
        user = self.users[user_id]
        duration = duration_map[user.traffic_type]
        duration = max(30, duration)
        
        yield self.env.timeout(duration)
        
        # User sai
        current_cell = self.cells[user.cell_id]
        current_cell.remove_user(user_id)
        user.departure_time = self.env.now
    
    def control_loop(self):
        """Loop principal de controle (IA decision)"""
        while True:
            yield self.env.timeout(1)  # A cada 1 segundo
            
            # 1. Coleta telemetria
            telemetry = self.ric.collect_telemetry()
            
            # 2. RIC chama xApp para decisões
            decisions = self.ric.make_decisions(telemetry)
            
            # 3. Executa handovers
            self.ric.execute_decisions(decisions)
            
            # 4. Calcula métricas
            metrics = self.ric.calculate_metrics()
    
    def run(self, duration_seconds):
        """Executa simulação"""
        self.env.process(self.user_arrival_process())
        self.env.process(self.control_loop())
        
        self.env.run(until=duration_seconds)
        
        return self.ric.metrics_history
```

**Fluxo temporal:**
```
t=0s      Inicia simulação
t=20s     Primeiro user chega
t=21s     Control loop: coleta telemetria, chama xApp, executa handover
t=22s     Control loop continua...
t=120s    Primeiro user sai
...
t=3600s   Simulação termina (1 hora)
```

---

## 3. Treino do Modelo IA

### 3.1 Geração de Dataset

```python
def generate_training_data(num_episodes=100):
    """Gera dataset para treino"""
    X = []
    y = []
    
    for episode in range(num_episodes):
        sim = RANSimulator(config)
        metrics_history = sim.run(duration=3600)  # 1h cada
        
        # Extrai features e labels de cada timestep
        for t in range(len(metrics_history)):
            features = metrics_history[t]['features']  # [prb0, prb1, ue0, ue1, ...]
            
            # Label: "estado é balanceado?"
            # Definição: std dev de PRB < 20%
            is_balanced = 1 if metrics_history[t]['load_imbalance'] < 20 else 0
            
            X.append(features)
            y.append(is_balanced)
    
    return np.array(X), np.array(y)
```

### 3.2 Arquitetura MLP

```python
import tensorflow as tf

class LoadBalancerMLP(tf.keras.Model):
    def __init__(self, input_dim=8):  # 4 PRB + 4 UE count
        super().__init__()
        self.dense1 = tf.keras.layers.Dense(64, activation='relu')
        self.dropout1 = tf.keras.layers.Dropout(0.3)
        self.dense2 = tf.keras.layers.Dense(32, activation='relu')
        self.dropout2 = tf.keras.layers.Dropout(0.2)
        self.output_layer = tf.keras.layers.Dense(2, activation='softmax')
        # Output: [prob_imbalanced, prob_balanced]
    
    def call(self, inputs, training=False):
        x = self.dense1(inputs)
        x = self.dropout1(x, training=training)
        x = self.dense2(x)
        x = self.dropout2(x, training=training)
        return self.output_layer(x)

# Treino
X_train, y_train = generate_training_data()
model = LoadBalancerMLP()
model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
model.fit(X_train, y_train, epochs=10, batch_size=32, validation_split=0.2)
```

---

## 4. Interfaces O-RAN Simuladas

### O1 Interface (Telemetria)
```python
# RIC recebe dados da RAN via O1
telemetry = {
    'timestamp': 42,
    'cells': {
        'cell_0': {'prb_usage': 75.5, 'ue_count': 23, 'throughput': 450},
        'cell_1': {'prb_usage': 45.2, 'ue_count': 12, 'throughput': 280},
        ...
    }
}
```

### E2AP Interface (Controle)
```python
# RIC envia controle para RAN via E2AP
decisions = [
    (user_id=5, from_cell=0, to_cell=3),    # Handover
    (user_id=12, from_cell=2, to_cell=1),   # Handover
]
```

---

## 5. Padrão de Design

**MVC (Model-View-Controller):**
- **Model:** Cell, User, metrics
- **View:** Plots, tabelas de resultados
- **Controller:** RIC, xApp

**Observer Pattern:**
- RIC observa estado das células
- RIC notifica xApp para tomar decisões

---

**Versão:** 1.0  
**Data:** 2026-05-12
