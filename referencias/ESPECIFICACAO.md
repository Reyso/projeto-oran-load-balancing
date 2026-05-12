# Especificação Técnica: Load Balancing com IA em O-RAN

---

## 1. Visão Geral do Sistema

### Problema
Em redes 5G/O-RAN, **distribuição desequilibrada de usuários** entre células leva a:
- Algumas células **sobrecarregadas** (PRB > 80%), degradando QoS
- Outras células **subutilizadas** (PRB < 20%), desperdiçando capacidade
- Aumento de **handovers desnecessários** e falhas de conexão

### Solução Proposta
Desenvolver um **xApp** (aplicação IA) que roda no **Near-RT RIC** para decidir intelligentemente:
- **Quais usuários** fazer handover
- **Para qual célula** movê-los
- **Quando** executar a ação

Objetivo: **minimizar desequilíbrio de carga** mantendo **fairness de throughput**.

---

## 2. Arquitetura de Alto Nível

```
┌─────────────────────────────────────────────────────┐
│           O-RAN Architecture                        │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌──────────────────────────────────────────┐      │
│  │         Near-RT RIC (< 100ms latência)  │      │
│  │  ┌────────────────────────────────────┐ │      │
│  │  │  xApp (Load Balancing - IA)        │ │      │
│  │  │                                    │ │      │
│  │  │  Input:  Telemetria (PRB, UE#)    │ │      │
│  │  │  Output: Decisões de Handover      │ │      │
│  │  │  Model:  MLP (simples) → DQN      │ │      │
│  │  └────────────────────────────────────┘ │      │
│  └──────────────────────────────────────────┘      │
│           ↑                        ↓               │
│        O1 (telemetria)        E2AP (controle)      │
│           ↑                        ↓               │
│  ┌──────────────────────────────────────────┐      │
│  │              RAN (Cells)                 │      │
│  │  ┌──────────┬──────────┬──────────┐      │      │
│  │  │ Cell 0   │ Cell 1   │ Cell 2   │      │      │
│  │  │ [Users]  │ [Users]  │ [Users]  │      │      │
│  │  └──────────┴──────────┴──────────┘      │      │
│  └──────────────────────────────────────────┘      │
│                                                     │
└─────────────────────────────────────────────────────┘
```

---

## 3. Componentes Principais

### 3.1 Simulador (SimPy)
**Responsabilidade:** Simular RAN 5G com usuários dinâmicos

**Parâmetros:**
- 4 células pequenas (small cells)
- Cada célula: 106 PRBs (20 MHz 5G NR)
- Usuários chegam/saem continuamente (Poisson)
- Coleta telemetria a cada 100ms

**Saída:** Histórico de telemetria (PRB%, UE count, throughput)

### 3.2 Near-RT RIC (Orquestrador)
**Responsabilidade:** Coordenar simulação e aplicar decisões IA

**Funções:**
- Receber telemetria das células (O1 interface simulada)
- Chamar xApp para tomar decisão
- Executar handovers (E2AP simulado)
- Coletar métricas de resultado

### 3.3 xApp (Agente IA) — CORE
**Responsabilidade:** Tomar decisões de load balancing

**Input:**
```python
{
    'prb_usage': [75.5, 45.2, 80.0, 30.1],      # % PRB de cada célula
    'ue_count': [23, 12, 26, 8],                 # # usuários de cada célula
    'throughput': [450, 280, 520, 150]           # Mbps total de cada célula
}
```

**Output:**
```python
[
    (user_id=5, from_cell=0, to_cell=3),         # Handover user 5 de cell0 → cell3
    (user_id=12, from_cell=2, to_cell=1),        # Handover user 12 de cell2 → cell1
    # ... outras ações
]
```

**Modelos IA (evolução):**
- **V0.1:** Regra threshold (baseline)
- **V0.2:** MLP simples (supervisionado)
- **V1:** DQN (Reinforcement Learning)

### 3.4 Avaliação
**Responsabilidade:** Comparar IA vs baseline, gerar métricas e gráficos

**Métricas:**
- Load imbalance (std dev PRB%)
- Handover count (custo)
- Fairness (Jain index)
- Avg throughput per user
- Processing time

---

## 4. Fluxo de Dados

```
1. SIMULAÇÃO
   └─> Gera tráfego (users chegam/saem)
   
2. COLETA DE TELEMETRIA
   └─> A cada 100ms: [PRB%, UE#, throughput]
   
3. xAPP (IA DECISION)
   ├─> Input: Estado das células
   ├─> Modelo IA prediz handovers ótimos
   └─> Output: Lista de ações
   
4. EXECUTA HANDOVERS
   └─> Move usuários entre células
   
5. CALCULA MÉTRICAS
   ├─> Load imbalance
   ├─> Handover cost
   ├─> Fairness
   └─> Throughput
   
6. ARMAZENA DADOS
   └─> Histórico para análise
```

---

## 5. Treino e Avaliação

### Fase 1: Geração de Dataset (1-2 dias)
```
for episode in 100 episódios:
    Simula 1 hora de tráfego 5G
    Coleta telemetria (prb%, ue#, throughput)
    Label: "estado está balanceado?" (PRB std < 20%)
    → X_train, y_train
```

### Fase 2: Treino do Modelo (1 dia)
```
X_train: features [PRB_cell0, ..., UE_cell0, ...]
y_train: labels [balanced/imbalanced]
Model: MLP (64→32→output)
Loss: CrossEntropy
Epochs: 10
Validation: 20% dos dados
```

### Fase 3: Avaliação (1-2 dias)
```
Rodadas de simulação:
├─ Baseline (threshold rule)
├─ IA (modelo treinado)
└─ Compara métricas

Gera tabelas e gráficos
```

---

## 6. Implementação - Estrutura de Código

```
projeto-oran-load-balancing/
├── simulator/
│   ├── cell.py              # Class Cell
│   ├── user.py              # Class User
│   ├── ric.py               # Class RIC (orquestrador)
│   ├── xapp.py              # Class xApp (agente IA)
│   └── environment.py       # SimPy environment
│
├── ai/
│   ├── models.py            # MLP model
│   ├── training.py          # Script de treino
│   └── drl_agent.py         # DQN (evolução)
│
├── data/
│   ├── generator.py         # Gera dataset
│   └── processor.py         # Processa telemetria
│
├── evaluation/
│   ├── baseline.py          # Baseline (threshold)
│   ├── compare.py           # Comparação IA vs baseline
│   └── metrics.py           # Cálculo de métricas
│
├── paper/
│   ├── paper.md             # Paper em markdown
│   └── figures/             # Gráficos, tabelas
│
├── config.py                # Parâmetros realistas
├── requirements.txt
└── README.md
```

---

## 7. Métricas de Sucesso

### Implementação
- ✅ Simulador funcionando (gera dados realistas)
- ✅ Modelo IA treinado (acurácia > 70%)
- ✅ Comparação IA vs baseline (IA melhor)
- ✅ Código documentado

### Paper
- ✅ 6-8 páginas
- ✅ Introdução, metodologia, experimentos, resultados
- ✅ Gráficos e tabelas de comparação
- ✅ Discussão de resultados

### Timeline
- ✅ V0 em 2 semanas
- ✅ Pronto para apresentação

---

## 8. Viabilidade

**Recursos disponíveis:**
- 40 horas/semana × 2 semanas = 80 horas totais
- 4 pessoas para paralelizar trabalho

**Escopo:**
- Simulador simples em Python (~500 linhas)
- MLP simples (~100 linhas)
- Coleta/análise de dados (~300 linhas)
- Paper (~2000 palavras)

**Total:** ~900 linhas de código + paper
**Estimado:** 50-60 horas de implementação + 20h paper

✅ **Viável em 2 semanas**

---

## 9. Próximos Passos

1. **Todos leem** este documento
2. **Confirmam** parâmetros em PARAMETROS_REALISTAS.md
3. **Discutem** arquitetura em ARQUITETURA.md
4. **Iniciam** conforme TIMELINE.md

---

**Versão:** 1.0  
**Data:** 2026-05-12  
**Status:** ✅ Aprovado para implementação
