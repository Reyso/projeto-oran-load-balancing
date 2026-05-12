# Como Testar o Simulador O-RAN

Guia prático para validar a implementação do simulador.

---

## 🚀 Início Rápido

### Passo 1: Ativar o Ambiente

```bash
# Ativar ambiente conda
source /home/rey/miniconda3/etc/profile.d/conda.sh
conda activate oran

# Verificar que está ativado (deve aparecer (oran) no prompt)
python --version
```

### Passo 2: Navegar até o Diretório

```bash
cd /media/rey/bk/UFPA/Mestrado/2026.1/Redes_comunicacao/projeto-oran-load-balancing
```

### Passo 3: Executar Testes

```bash
# Opção A: Testes unitários rápidos (10 testes, ~1 segundo)
pytest tests/test_simulator.py -v

# Opção B: Simulação rápida (120 segundos)
python main.py

# Opção C: Suite de testes completa (componentes + simulações)
python test_full.py
```

---

## 📋 Testes Disponíveis

### Teste 1: Testes Unitários (MAIS RÁPIDO - 1s)

```bash
pytest tests/test_simulator.py -v
```

**O que testa:**
- ✅ Inicialização de Cell (célula)
- ✅ Cálculos de PRB (recursos)
- ✅ Inicialização de User (usuário)
- ✅ Tipos de tráfego (low/medium/high)
- ✅ Adição/remoção de usuários
- ✅ Capacidade máxima de células
- ✅ Inicialização de RIC
- ✅ Coleta de telemetria
- ✅ Cálculo de métricas
- ✅ Fairness index

**Resultado esperado:**
```
====== 10 passed in 0.32s ======
```

---

### Teste 2: Simulação Rápida (RÁPIDO - 30s)

```bash
python main.py
```

**O que faz:**
- Cria 4 células
- Simula 120 segundos
- Usuários chegam/saem
- Coleta métricas a cada segundo
- Gera `test_results.json` com histórico

**Resultado esperado:**
```
✅ Simulador test completed successfully!
Final Metrics:
  Load Imbalance: ~2.67%
  Fairness (Jain): ~0.787
  Avg Throughput: ~3.37 Mbps
  Total Users: ~4-6
```

---

### Teste 3: Suite Completa (DETALHADO - 5min)

```bash
python test_full.py
```

**6 testes em sequência:**

1. **TEST 1: Basic Components** (Instant)
   - Cria Cell e User
   - Verifica propriedades

2. **TEST 2: Metrics Calculation** (Instant)
   - Cria células com carga desbalanceada
   - Calcula load_imbalance, fairness, throughput

3. **TEST 3: Baseline Load Balancing** (Instant)
   - Aplica regra threshold
   - Mostra antes/depois

4. **TEST 4: Short Simulation** (10s)
   - Simula 30 segundos
   - 5-10 usuários típicos

5. **TEST 5: Longer Simulation** (30s)
   - Simula 300 segundos (5 minutos)
   - 20-30 usuários
   - Gera estatísticas completas

6. **TEST 6: Data Export** (5s)
   - Salva dados em JSON
   - Verifica exportação

**Resultado esperado:**
```
✅ PASS - Components
✅ PASS - Metrics
✅ PASS - Baseline
✅ PASS - Simulation (30s)
✅ PASS - Simulation (300s)
✅ PASS - Data Export

Total: 6/6 tests passed
```

---

## 🔍 Analisar Resultados

### Verificar Arquivo de Resultados

```bash
# Ver primeiras 50 linhas
head -50 test_results.json

# Contar quantos timesteps foram coletados
cat test_results.json | python -m json.tool | grep timestamp | wc -l

# Ver últimas métricas
tail -50 test_results.json
```

### Extrair Estatísticas

```python
import json

with open('test_results.json', 'r') as f:
    data = json.load(f)

metrics = data['metrics_history']

# Load imbalance (desequilíbrio de carga)
load_imbalances = [m['load_imbalance'] for m in metrics]
print(f"Load Imbalance - Min: {min(load_imbalances):.2f}%, "
      f"Max: {max(load_imbalances):.2f}%, "
      f"Mean: {sum(load_imbalances)/len(load_imbalances):.2f}%")

# Fairness (equidade)
fairnesses = [m['fairness'] for m in metrics]
print(f"Fairness - Min: {min(fairnesses):.3f}, "
      f"Max: {max(fairnesses):.3f}, "
      f"Mean: {sum(fairnesses)/len(fairnesses):.3f}")
```

---

## 🎯 Checklist de Validação

### ✅ Verificar Cada Componente

```bash
# 1. Verificar que Cell funciona
python -c "from simulator import Cell; c = Cell(0); print('Cell OK')"

# 2. Verificar que User funciona
python -c "from simulator import User; u = User(0, 0, 0); print('User OK')"

# 3. Verificar que RIC funciona
python -c "from simulator import NearRTRIC; from simulator import Cell; \
cells = [Cell(i) for i in range(4)]; ric = NearRTRIC(cells); \
print('RIC OK')"

# 4. Verificar que SimPy funciona
python -c "from simulator import RANSimulator; from config import REALISTIC_SCENARIO; \
sim = RANSimulator(REALISTIC_SCENARIO); print('SimPy OK')"

# 5. Verificar que Baseline funciona
python -c "from evaluation.baseline import ThresholdBaseline; \
b = ThresholdBaseline(); print('Baseline OK')"

# 6. Verificar que Config carrega
python -c "from config import REALISTIC_SCENARIO; \
print(f'Config OK - {REALISTIC_SCENARIO[\"num_cells\"]} cells')"
```

**Resultado esperado:**
```
Cell OK
User OK
RIC OK
SimPy OK
Baseline OK
Config OK - 4 cells
```

---

## 📊 Métricas Esperadas

### Load Imbalance (σ PRB%)

```
Excelente:  0-10%
Bom:        10-20%
Aceitável:  20-30%
Ruim:       >30%

Esperado em nossos testes: 0-5% (poucos usuários ainda)
```

### Fairness (Jain Index)

```
Excelente:  0.95-1.0
Muito Bom:  0.90-0.95
Bom:        0.80-0.90
Aceitável:  0.70-0.80
Ruim:       <0.70

Esperado em nossos testes: 0.78-0.95 (varia com número de users)
```

### Throughput Médio

```
Por user:  0.5-20 Mbps (depende do tipo de tráfego)
Total:     varia com número de users

Esperado: Se 4 users × média 5 Mbps = ~20 Mbps total
```

---

## 🐛 Troubleshooting

### Erro: "ModuleNotFoundError: No module named 'simulator'"

```bash
# Solução: Certifique-se que está no diretório correto
pwd  # Deve terminar em: projeto-oran-load-balancing

# Se não estiver:
cd /media/rey/bk/UFPA/Mestrado/2026.1/Redes_comunicacao/projeto-oran-load-balancing
```

### Erro: "conda: command not found"

```bash
# Solução: Ativar conda primeiro
source /home/rey/miniconda3/etc/profile.d/conda.sh

# Depois ativar ambiente
conda activate oran
```

### Erro: "No module named 'simpy'"

```bash
# Solução: Reinstalar dependências
conda activate oran
pip install -q simpy numpy pandas tensorflow matplotlib seaborn scipy pytest
```

### Simulação muito lenta

```bash
# Normal: 
#   - 30s sim: ~1-2 segundos de wall clock
#   - 300s sim: ~10-15 segundos de wall clock
#   - 3600s sim: ~60-90 segundos de wall clock

# Se estiver muito lenta (>2min para 300s):
#   - Verificar se CPU está sobrecarregada
#   - Fechar outros programas
#   - Rodar em terminal limpo
```

---

## 📈 Gráficos e Visualização

### Gerar gráfico de Load Imbalance (Após rodar test_full.py)

```python
import json
import matplotlib.pyplot as plt

with open('test_results.json', 'r') as f:
    data = json.load(f)

metrics = data['metrics_history']
timestamps = [m['timestamp'] for m in metrics]
load_imbalances = [m['load_imbalance'] for m in metrics]

plt.figure(figsize=(12, 6))
plt.plot(timestamps, load_imbalances, linewidth=2)
plt.xlabel('Time (seconds)')
plt.ylabel('Load Imbalance (σ%)')
plt.title('Load Imbalance Over Time')
plt.grid(True)
plt.savefig('load_imbalance.png', dpi=150)
print("✅ Saved: load_imbalance.png")
```

---

## 🔄 Workflow de Testes Recomendado

### Para Validação Rápida (2 minutos)

```bash
# 1. Ativar ambiente
source /home/rey/miniconda3/etc/profile.d/conda.sh
conda activate oran

# 2. Rodar testes unitários
pytest tests/test_simulator.py -v

# 3. Rodar simulação rápida
python main.py

# ✅ Pronto! Simulador está funcionando
```

### Para Validação Completa (5 minutos)

```bash
# 1. Ativar ambiente
source /home/rey/miniconda3/etc/profile.d/conda.sh
conda activate oran

# 2. Rodar suite de testes
python test_full.py

# 3. Analisar resultados
echo "Verifique os gráficos e estatísticas gerados"
```

---

## ✅ Checklist Final

```
[ ] Ambiente conda 'oran' criado
[ ] Dependências instaladas
[ ] pytest tests/test_simulator.py passa (10/10)
[ ] python main.py executa sem erros
[ ] test_results.json foi gerado
[ ] Métricas finais estão razoáveis
[ ] Baseline funciona
[ ] test_full.py passa (6/6)
[ ] test_export.json foi gerado
[ ] Pronto para próximas etapas (treino, avaliação)
```

---

**Status:** ✅ Todos os testes prontos para executar

Próximo passo: Treinar modelo IA com dados da simulação (T8)
