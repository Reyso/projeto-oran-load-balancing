# Geração e Processamento de Dados da Simulação

---

## 1. O que São os Dados?

### Dados de Entrada (Gerados)
- **Usuários chegando/saindo** (processo Poisson)
- **Tráfego variável** (tipos low/medium/high)
- **Distribuição aleatória** nas 4 células

### Dados de Saída (Coletados)
- **Telemetria:** PRB%, UE count, throughput (a cada 100ms)
- **Ações:** Handovers executados, resultados
- **Métricas:** Load imbalance, fairness, QoS

---

## 2. Fluxo de Geração de Dados

```
┌────────────────────────────────────────┐
│  1. SIMULAÇÃO (SimPy)                  │
│  - Users chegam/saem (Poisson)        │
│  - Distribuem-se nas 4 células        │
│  - Consomem PRBs, geram tráfego       │
└────────────────────────────────────────┘
                   ↓
┌────────────────────────────────────────┐
│  2. COLETA DE TELEMETRIA               │
│  - A cada 100ms:                       │
│    - PRB% de cada célula               │
│    - UE count de cada célula           │
│    - Throughput total                  │
└────────────────────────────────────────┘
                   ↓
┌────────────────────────────────────────┐
│  3. RIC TOMA DECISÃO                   │
│  - Chama xApp (IA)                     │
│  - xApp prediz handovers               │
│  - Executa ações                       │
└────────────────────────────────────────┘
                   ↓
┌────────────────────────────────────────┐
│  4. CÁLCULO DE MÉTRICAS                │
│  - Load imbalance (std dev)            │
│  - Handover count                      │
│  - Fairness (Jain index)               │
│  - Avg throughput                      │
└────────────────────────────────────────┘
                   ↓
┌────────────────────────────────────────┐
│  5. ARMAZENAMENTO                      │
│  - Histórico em JSON/CSV               │
│  - Pronto para análise                 │
└────────────────────────────────────────┘
```

---

## 3. Exemplo Concreto de Dados (1º segundo de simulação)

### t = 0ms

```json
{
  "timestamp": 0,
  "cells": {
    "cell_0": {"prb_usage": 0.0, "ue_count": 0, "throughput": 0},
    "cell_1": {"prb_usage": 0.0, "ue_count": 0, "throughput": 0},
    "cell_2": {"prb_usage": 0.0, "ue_count": 0, "throughput": 0},
    "cell_3": {"prb_usage": 0.0, "ue_count": 0, "throughput": 0}
  },
  "metrics": {
    "load_imbalance": 0.0,
    "fairness": 0.0,
    "avg_throughput": 0.0
  }
}
```

### t = 100ms (primeiro usuário chegou)

```json
{
  "timestamp": 100,
  "cells": {
    "cell_0": {"prb_usage": 3.8, "ue_count": 1, "throughput": 2.5},
    "cell_1": {"prb_usage": 0.0, "ue_count": 0, "throughput": 0},
    "cell_2": {"prb_usage": 0.0, "ue_count": 0, "throughput": 0},
    "cell_3": {"prb_usage": 0.0, "ue_count": 0, "throughput": 0}
  },
  "metrics": {
    "load_imbalance": 1.9,      # std dev de [3.8, 0, 0, 0]
    "fairness": 0.25,            # só 1 user, não é fair
    "avg_throughput": 0.625      # 2.5 / 4 células
  }
}
```

### t = 12000ms (20 segundos depois - mais usuários)

```json
{
  "timestamp": 12000,
  "cells": {
    "cell_0": {"prb_usage": 57.0, "ue_count": 14, "throughput": 35.0},
    "cell_1": {"prb_usage": 23.0, "ue_count": 6, "throughput": 15.0},
    "cell_2": {"prb_usage": 45.0, "ue_count": 11, "throughput": 27.5},
    "cell_3": {"prb_usage": 15.0, "ue_count": 4, "throughput": 10.0}
  },
  "metrics": {
    "load_imbalance": 18.7,      # std dev: nem balanceado nem ruim
    "fairness": 0.84,             # Jain index: bom
    "avg_throughput": 21.9        # 87.5 Mbps / 4 = 21.9
  }
}
```

### t = 3600000ms (1 hora depois)

```json
{
  "timestamp": 3600000,
  "cells": {
    "cell_0": {"prb_usage": 72.5, "ue_count": 18, "throughput": 45.0},
    "cell_1": {"prb_usage": 81.0, "ue_count": 20, "throughput": 50.0},
    "cell_2": {"prb_usage": 48.0, "ue_count": 12, "throughput": 30.0},
    "cell_3": {"prb_usage": 35.5, "ue_count": 9, "throughput": 22.5},
  },
  "metrics": {
    "load_imbalance": 20.5,
    "fairness": 0.88,
    "avg_throughput": 36.9
  },
  "actions": [
    {"handover": "user_5", "from": "cell_1", "to": "cell_3"},
    {"handover": "user_12", "from": "cell_0", "to": "cell_2"}
  ]
}
```

---

## 4. Estrutura Completa de Um Episódio

```python
EPISODE_STRUCTURE = {
    'episode_id': 0,
    'duration_seconds': 3600,
    'timesteps': 3600 / (100/1000),  # 36000 timesteps
    'data': [
        {
            'timestamp_ms': 0,
            'cells': {...},
            'metrics': {...},
            'actions': [...]
        },
        {
            'timestamp_ms': 100,
            'cells': {...},
            'metrics': {...},
            'actions': [...]
        },
        # ... 35998 más ...
    ]
}

# Resultado final de 100 episódios:
# - 100 episódios × 36000 timesteps = 3.6 milhões de datapoints
```

---

## 5. Dataset de Treino para IA

### Extração de Features

```python
def extract_features(telemetry_timestep):
    """Converte telemetria em features para IA"""
    features = []
    
    # PRB% de cada célula (4 valores)
    for i in range(4):
        features.append(telemetry_timestep['cells'][f'cell_{i}']['prb_usage'])
    
    # UE count de cada célula (4 valores)
    for i in range(4):
        features.append(telemetry_timestep['cells'][f'cell_{i}']['ue_count'])
    
    # Total: 8 features
    return np.array(features)

# Exemplo:
# Input: telemetry com PRB=[57, 23, 45, 15], UE=[14, 6, 11, 4]
# Output: [57, 23, 45, 15, 14, 6, 11, 4]
```

### Label (Supervisão)

```python
def get_label(telemetry_timestep):
    """Define se estado é 'balanceado' ou 'imbalanceado'"""
    load_imbalance = telemetry_timestep['metrics']['load_imbalance']
    
    # Definição: PRB std dev < 20% = balanceado
    if load_imbalance < 20:
        return 1  # Balanced
    else:
        return 0  # Imbalanced

# Exemplos:
# load_imbalance = 18.7 → label = 1 (balanced)
# load_imbalance = 25.5 → label = 0 (imbalanced)
```

### Dataset Final

```python
# Após processar todos os 100 episódios:

X_train = [
    [57, 23, 45, 15, 14, 6, 11, 4],      # timestep 1
    [60, 25, 48, 17, 15, 6, 12, 4],      # timestep 2
    [58, 24, 46, 16, 14, 6, 11, 4],      # timestep 3
    # ... 3.6 milhões de amostras ...
]

y_train = [1, 1, 1, 0, 0, 1, 1, 0, ...]  # labels

# Shape
print(X_train.shape)  # (3600000, 8)
print(y_train.shape)  # (3600000,)

# Distribuição de labels
balanced_count = np.sum(y_train)          # ~40% balanced
imbalanced_count = len(y_train) - balanced_count  # ~60% imbalanced
```

---

## 6. Processamento Prático em Python

```python
import json
import numpy as np
import pandas as pd
from pathlib import Path

class DataProcessor:
    def __init__(self, telemetry_file):
        self.telemetry_file = telemetry_file
        
    def load_telemetry(self):
        """Carrega dados brutos da simulação"""
        with open(self.telemetry_file, 'r') as f:
            data = json.load(f)
        return data
    
    def extract_features_and_labels(self, telemetry_data):
        """Processa telemetria em dataset de treino"""
        X = []
        y = []
        
        for episode in telemetry_data:
            for timestep in episode['data']:
                # Features
                features = []
                for i in range(4):
                    features.append(timestep['cells'][f'cell_{i}']['prb_usage'])
                for i in range(4):
                    features.append(timestep['cells'][f'cell_{i}']['ue_count'])
                
                X.append(features)
                
                # Label
                load_imbalance = timestep['metrics']['load_imbalance']
                y.append(1 if load_imbalance < 20 else 0)
        
        return np.array(X), np.array(y)
    
    def save_as_csv(self, X, y, output_file):
        """Salva dataset em CSV"""
        df = pd.DataFrame(X, columns=[
            'prb_cell0', 'prb_cell1', 'prb_cell2', 'prb_cell3',
            'ue_cell0', 'ue_cell1', 'ue_cell2', 'ue_cell3'
        ])
        df['is_balanced'] = y
        df.to_csv(output_file, index=False)
        
        return df

# Uso:
processor = DataProcessor('telemetry_data.json')
telemetry = processor.load_telemetry()
X_train, y_train = processor.extract_features_and_labels(telemetry)
df = processor.save_as_csv(X_train, y_train, 'training_data.csv')

print(f"Dataset salvo: {df.shape[0]} amostras, {df.shape[1]} features")
print(f"Distribuição: {(y_train == 1).sum()} balanced, {(y_train == 0).sum()} imbalanced")
```

---

## 7. Validação de Dados

```python
# Checklist de validação

def validate_dataset(X, y):
    """Valida integridade do dataset"""
    checks = []
    
    # 1. Shape
    checks.append(f"✓ X shape: {X.shape} (amostras, features)")
    checks.append(f"✓ y shape: {y.shape}")
    
    # 2. Valores realistas
    prb_min, prb_max = X[:, :4].min(), X[:, :4].max()
    checks.append(f"✓ PRB range: {prb_min:.1f}% - {prb_max:.1f}%")
    
    ue_min, ue_max = X[:, 4:].min(), X[:, 4:].max()
    checks.append(f"✓ UE count range: {ue_min:.0f} - {ue_max:.0f}")
    
    # 3. Distribuição de labels
    balanced = (y == 1).sum()
    imbalanced = (y == 0).sum()
    checks.append(f"✓ Labels: {balanced} balanced ({100*balanced/len(y):.1f}%), "
                  f"{imbalanced} imbalanced ({100*imbalanced/len(y):.1f}%)")
    
    # 4. NaN/Inf
    nan_count = np.isnan(X).sum()
    inf_count = np.isinf(X).sum()
    checks.append(f"✓ NaN: {nan_count}, Inf: {inf_count}")
    
    # 5. Variance (features devem ter variância)
    variances = X.var(axis=0)
    checks.append(f"✓ Min feature variance: {variances.min():.2f}")
    
    for check in checks:
        print(check)

# Resultado esperado:
# ✓ X shape: (3600000, 8) (amostras, features)
# ✓ y shape: (3600000,)
# ✓ PRB range: 0.0% - 100.0%
# ✓ UE count range: 0 - 26
# ✓ Labels: 1512000 balanced (42.0%), 2088000 imbalanced (58.0%)
# ✓ NaN: 0, Inf: 0
# ✓ Min feature variance: 12.34
```

---

## 8. Tamanho dos Dados

```python
# Estimativas de armazenamento

SIZES = {
    'telemetry_per_episode': 3600 / 0.1 * 100,  # ~3.6 MB em JSON
    'num_episodes': 100,
    'total_telemetry': '360 MB',
    
    'X_train': (3600000, 8) * 8 / (1024**3),    # ~0.21 GB (float64)
    'y_train': 3600000 * 1 / (1024**3),         # ~0.003 GB (int)
    'dataset_csv': '~100 MB',
}

# Conclusão: Tudo cabe fácil em RAM/disco
```

---

**Versão:** 1.0  
**Data:** 2026-05-12
