# Timeline: 2 Semanas (80 horas totais)

**Equipe:** 4 pessoas × 10h/semana

---

## SEMANA 1 - Setup & Baseline (40h)

### Dia 1-2 (Segunda-Terça): Setup & Arquitetura Base

| Pessoa | Tarefa | Tempo | Deliverable |
|--------|--------|-------|------------|
| **P1** | Setup projeto + Git | 2h | Repo estruturado |
| **P1** | Implement Cell, User classes | 3h | `simulator/cell.py`, `simulator/user.py` |
| **P2** | Setup dependencies (SimPy, TF, etc) | 1h | `requirements.txt` |
| **P2** | Dataset gerator scaffold | 2h | `data/generator.py` (estrutura) |
| **P3** | Baseline (threshold rule) | 3h | `evaluation/baseline.py` |
| **P4** | Paper skeleton (intro + structure) | 2h | `paper/paper.md` |

**Total D1-2:** 13h  
**Checkpoint:** Estrutura base pronta, pode compilar/rodar

---

### Dia 3-4 (Quarta-Quinta): Simulador Funcional

| Pessoa | Tarefa | Tempo | Deliverable |
|--------|--------|-------|------------|
| **P1** | RIC class + telemetry collection | 4h | `simulator/ric.py` |
| **P1** | SimPy environment integration | 2h | `simulator/environment.py` rodando |
| **P2** | Gera 5-10 episódios de treino | 3h | Dataset pequeno (JSON/CSV) |
| **P2** | Data validation script | 1h | `data/processor.py` (validação) |
| **P3** | Eval metrics (load imbalance, fairness) | 3h | `evaluation/metrics.py` |
| **P4** | Background + Methodology (paper) | 2h | 2 páginas |

**Total D3-4:** 15h  
**Checkpoint:** Simulador gera dados reais, baseline funciona

---

### Dia 5 (Sexta): Dataset & Modelo MLP

| Pessoa | Tarefa | Tempo | Deliverable |
|--------|--------|-------|------------|
| **P1** | Debug simulator + otimizações | 2h | Simulator estável |
| **P2** | Gera 100 episódios completos | 3h | Dataset completo (3.6M samples) |
| **P2** | Train MLP v0.1 (simples) | 2h | Modelo treinado, acurácia > 70% |
| **P3** | Rodas comparação baseline vs rule | 2h | Tabela com resultados |
| **P4** | Figuras & gráficos exploratórios | 1h | 2-3 gráficos |

**Total D5:** 10h  
**Deliverable SEMANA 1:** ✅ **V0 FUNCIONAL**

---

## Entregáveis Semana 1

```
✅ Simulador rodando (SimPy)
✅ Coleta telemetria automática
✅ Dataset de treino (100 episódios)
✅ Baseline (threshold rule)
✅ MLP simples treinado
✅ Comparação inicial (tabelas/gráficos)
✅ Paper: Intro + Methodology
```

---

## SEMANA 2 - Refinamento & Paper (40h)

### Dia 6 (Segunda): Refino do Modelo

| Pessoa | Tarefa | Tempo | Deliverable |
|--------|--------|-------|------------|
| **P1** | Debug/scale simulator | 2h | Mais users/cells se preciso |
| **P2** | Refine MLP (hyperparameter tuning) | 3h | Acurácia > 75% |
| **P2** | Test em scenario novo (val set) | 1h | Validação cruzada |
| **P3** | Gera mais episódios (200 total) | 2h | Dataset maior |
| **P3** | Compara mais cenários | 2h | Tabela resumida |
| **P4** | Escreve Experiments section | 2h | 1-2 páginas |

**Total D6:** 12h

---

### Dia 7 (Terça): Análise & Gráficos

| Pessoa | Tarefa | Tempo | Deliverable |
|--------|--------|-------|------------|
| **P1** | Performance analysis | 1h | Latency, throughput analysis |
| **P2** | Fine-tune model final | 2h | Versão final do MLP |
| **P3** | Generate all plots/tables | 3h | 5-6 figuras pro paper |
| **P3** | Write Results section | 2h | Results formalizados |
| **P4** | Escreve Discussion | 2h | Insights e future work |

**Total D7:** 10h

---

### Dia 8-9 (Quarta-Quinta): Escrita & Integração

| Pessoa | Tarefa | Tempo | Deliverable |
|--------|--------|-------|------------|
| **P1** | Final code cleanup + docs | 2h | Código comentado |
| **P2** | Model documentation | 1h | README do modelo |
| **P3** | Results verification | 1h | Double-check números |
| **P4** | Paper final review & edit | 3h | Paper pronto (6-8 pág) |
| **P4** | Create presentation slides | 2h | Slides (opcional) |
| **TODOS** | Integration test | 2h | Tudo junto funciona? |

**Total D8-9:** 11h

---

### Dia 10 (Sexta): Finalização & Apresentação

| Pessoa | Tarefa | Tempo | Deliverable |
|--------|--------|-------|------------|
| **TODOS** | Final fixes | 2h | Bugs finais |
| **P1** | Create final submission package | 1h | README + estrutura clara |
| **P4** | Final paper review | 1h | Paper polido |
| **TODOS** | Rehearse presentation | 2h | Todos sabem o que falar |
| **TODOS** | Submit | 1h | ✅ ENTREGUE |

**Total D10:** 7h

---

## Entregáveis Semana 2

```
✅ MLP refinado (acurácia > 75%)
✅ Comparação IA vs baseline completa
✅ Métricas e gráficos finais
✅ Paper completo (6-8 páginas)
✅ Código comentado e documentado
✅ Apresentação pronta
```

---

## Horas por Pessoa

| Pessoa | Responsabilidade | Horas Sem 1 | Horas Sem 2 | Total |
|--------|------------------|-----------|-----------|-------|
| **P1** | Simulator core | 12h | 5h | **17h** |
| **P2** | IA & treino | 11h | 10h | **21h** |
| **P3** | Evaluation & métricas | 11h | 11h | **22h** |
| **P4** | Paper & documentação | 6h | 14h | **20h** |
| **Total** | | **40h** | **40h** | **80h** |

---

## Checkpoints Críticos

| Data | O quê | Esperado | Status |
|------|-------|----------|--------|
| **D2** | Estrutura base | Code compila | 🟢 Go/No-go |
| **D4** | Simulador funcional | Coleta dados realistas | 🟢 Go/No-go |
| **D5** | V0 com dados | Dataset + MLP rodando | 🟢 Go/No-go |
| **D6** | Refino completo | Acurácia > 75% | 🟢 Go/No-go |
| **D9** | Paper draft | Pronto para review | 🟢 Go/No-go |
| **D10** | Final | Tudo entregue | ✅ DONE |

---

## Backup Plan (Se atrasar)

**Se D5 não sair:**
- Usar MLP pré-treinado simples
- Focar em gráficos bonitos

**Se dataset não sair:**
- Usar dados sintéticos pequenos (1-10 episódios)
- Rodar quick demo do modelo

**Se paper atrasar:**
- Draft é melhor que nada
- Pode editar depois da apresentação

---

## Reuniões Diárias (15 min)

**9:00 AM Diário:**
- O quê cada um fez ontem
- Bloqueadores
- Plano de hoje

**Quinta PM (4:00 PM):**
- Review semanal
- Ajustes para próxima semana

---

## Como Acompanhar Progresso

```
Opção 1: Tarefas no GitHub
- Cada tarefa = 1 issue
- Move entre: Todo → In Progress → Done

Opção 2: Spreadsheet compartilhado
- Colunas: Tarefa | Pessoa | % Completo | D1 | D2 | ... | D10

Opção 3: README Progress
- Atualiza a cada dia status
```

---

**Versão:** 1.0  
**Data:** 2026-05-12  
**Status:** Pronto para execução
