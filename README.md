# Projeto: Load Balancing com IA em O-RAN

**Disciplina:** Redes e Comunicação com Foco em IA  
**Instituição:** UFPA - Mestrado 2026.1  
**Duração:** 2 semanas (80 horas totais)  
**Equipe:** 4 pessoas × 10h/semana

---

## 📋 Visão Geral

Implementar um **xApp O-RAN** (aplicação inteligente que roda no Near-RT RIC) para **otimizar load balancing** em uma rede 5G usando **Reinforcement Learning**.

O sistema aprenderá a redistribuir usuários entre células de forma inteligente, minimizando desequilíbrio de carga e maximizando fairness de throughput.

---

## 🎯 Objetivo Final

Entregar:
1. **V0 Funcional** — simulador + modelo IA simples operacional
2. **Comparação** — IA vs baseline (regra threshold)
3. **Paper** — 6-8 páginas descrevendo abordagem, experimentos e resultados

---

## 📂 Estrutura de Documentação

Este diretório contém:

- **README.md** (este arquivo) — visão geral
- **ESPECIFICACAO.md** — especificação técnica completa
- **ARQUITETURA.md** — componentes e fluxo de dados
- **PARAMETROS_REALISTAS.md** — valores baseados em papers 3GPP/5G
- **DADOS_SIMULACAO.md** — como gerar e processar dados
- **TIMELINE.md** — plano de 2 semanas com divisão de trabalho
- **METRICAS.md** — métricas que serão coletadas
- **REFERENCIAS.md** — papers e fontes usadas

---

## 🚀 Começar

1. **Leia primeiro:** ESPECIFICACAO.md
2. **Entenda a arquitetura:** ARQUITETURA.md
3. **Configure parâmetros:** PARAMETROS_REALISTAS.md
4. **Implemente:** Veja TIMELINE.md para divisão de tarefas

---

## 📊 O que vocês vão entregar

### Semana 1
- [ ] Simulador base funcionando
- [ ] Coleta de telemetria
- [ ] Baseline (regra threshold)
- [ ] Dataset de treino

### Semana 2
- [ ] Modelo IA treinado
- [ ] Comparação IA vs baseline
- [ ] Métricas e gráficos
- [ ] Paper redigido

---

## 💡 Tecnologias Utilizadas

```
Python 3.10+
├── simpy                    # Discrete-event simulation
├── numpy                    # Cálculos
├── pandas                   # Manipulação de dados
├── tensorflow/pytorch       # Treinar IA (MLP)
├── matplotlib/seaborn       # Visualização
└── stable-baselines3        # RL (evolução futura)
```

---

## 📞 Próximos Passos

1. Todos leiem **ESPECIFICACAO.md**
2. Discutam **ARQUITETURA.md** com o grupo
3. Confirmem **PARAMETROS_REALISTAS.md**
4. Iniciem implementação conforme **TIMELINE.md**

---

**Versão:** 1.0  
**Última atualização:** 2026-05-12  
**Status:** Planejamento → Implementação
