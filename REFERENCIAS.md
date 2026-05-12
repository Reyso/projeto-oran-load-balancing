# Referências e Papers Utilizados

---

## 1. Papers O-RAN & Load Balancing com IA (2024-2025)

### Load Balancing com Reinforcement Learning

1. **Graph Reinforcement Learning for QoS-Aware Load Balancing in Open Radio Access Networks** (2025)
   - Autores: IEEE
   - URL: https://arxiv.org/html/2504.19499
   - Relevância: ⭐⭐⭐⭐⭐
   - Resumo: Usa GRL (Graph Neural Networks + RL) para load balancing em O-RAN
   - Parâmetros: 3-5 cells, 50-100 users, Guaranteed Bit Rate (GBR) + Best Effort (BE)
   - Métricas: QoS, fairness, throughput

2. **Deep Reinforcement Learning Approach to QoS-Aware Load Balancing in 5G under User Mobility** (2025)
   - URL: https://arxiv.org/abs/2510.24869
   - Relevância: ⭐⭐⭐⭐
   - Resumo: DRL para load balancing considerando mobilidade
   - Método: PPO (Proximal Policy Optimization)
   - Métrica: Cell Individual Offset (CIO) steering

3. **Connection Management xApp with Graph Neural Networks and RL** (2025)
   - Relevância: ⭐⭐⭐⭐⭐
   - Resumo: GNN + DRL para associação user-cell
   - Framework: O-RAN compliant
   - Performance: +80% throughput vs classical methods

### Simulação O-RAN

4. **ns-O-RAN: Simulating O-RAN 5G Systems in ns-3** (2024)
   - URL: https://dl.acm.org/doi/fullHtml/10.1145/3592149.3592161
   - Relevância: ⭐⭐⭐⭐
   - Resumo: Framework para integrar O-RAN com ns-3 (simulador)
   - Inclui: E2 interface, RIC integration, 3GPP protocol stack
   - Ferramenta: OpenRAN Gym

5. **REAL: Reinforcement Learning-Enabled xApps for O-RAN** (2025)
   - URL: https://arxiv.org/html/2502.00715
   - Relevância: ⭐⭐⭐⭐
   - Resumo: Framework de RL xApps com OSC RIC + srsRAN
   - Uso: Real-time slicing e resource management
   - Exemplo prático O-RAN

6. **Performance Evaluation of Scheduling in O-RAN 5G using NS-3** (2024)
   - URL: https://arxiv.org/html/2504.00417v1
   - Relevância: ⭐⭐⭐
   - Resumo: Comparação de scheduling policies (RR, MT, PF)
   - Ferramenta: ns-3 simulator
   - Métrica: Throughput vs número de users

### Latência e Timing O-RAN

7. **ChronoRAN: Analyzing Latency in 5G Systems** (2025)
   - URL: https://arxiv.org/pdf/2511.21277
   - Relevância: ⭐⭐⭐⭐
   - Resumo: Análise completa de latência em 5G/O-RAN
   - Breakdown: RIC (4-6ms), E2 (2-4ms), RAN (8-10ms)
   - Ferramenta: ChronoRAN simulator (3 ordens de magnitude mais rápido que MATLAB)

### Arquitetura O-RAN

8. **xApp for Traffic Steering and Load Balancing in O-RAN Architecture** (2024)
   - URL: https://www.semanticscholar.org/paper/xApp-for-Traffic-Steering-and-Load-Balancing-in-the-Ntassah-Dell'Aera/39ede50480c18b9a2fae78f88bf1225dab5b35cf
   - Relevância: ⭐⭐⭐⭐⭐
   - Resumo: DRL com GNN para user-cell association
   - Métrica: Handover fairness, QoS
   - Interface: E2 API compliant

9. **O-RAN xApps: Survey and Research Challenges** (2025)
   - URL: https://mentis.info/wp-content/uploads/2025/02/xApps_COMNET_2025.pdf
   - Relevância: ⭐⭐⭐⭐
   - Resumo: Survey completo de xApps em O-RAN
   - Cobre: Design, deployment, evaluation challenges

10. **ORANSlice: Open-Source 5G Network Slicing Platform for O-RAN** (2024)
    - URL: https://ece.northeastern.edu/wineslab/papers/Cheng2024ORANSlice.pdf
    - Relevância: ⭐⭐⭐
    - Resumo: Platform de slicing para O-RAN
    - Inclui: RL-based control, testbed

---

## 2. Papers 5G/NR & Tráfego (3GPP Standards)

### Especificações 3GPP

11. **3GPP TS 38.101: NR Frequency Bands** (v17+)
    - Relevância: ⭐⭐⭐⭐⭐
    - Conteúdo: Bandwidths, PRB allocations, FR1 (< 6GHz)
    - Nosso uso: 20 MHz → 106 PRBs

12. **3GPP TR 36.814: LTE/NR Traffic Models** (v12+)
    - Relevância: ⭐⭐⭐⭐⭐
    - Conteúdo: FTP, video streaming, VoIP models
    - Nosso uso: Session duration, arrival rates

### Medições Operacionais

13. **Understanding Operational 5G: A First Measurement Study on Commercial 5G Networks** (UCSD, 2020)
    - URL: https://xyzhang.ucsd.edu/papers/DXu_SIGCOMM20_5Gmeasure.pdf
    - Relevância: ⭐⭐⭐⭐
    - Resumo: Medições reais em redes 5G comerciais
    - Parâmetros: Throughput, latency, PRB usage real
    - Valida: Nossas suposições sobre tráfego

---

## 3. Ferramentas & Simuladores

### SimPy (Discrete-Event Simulation)

14. **SimPy Documentation** 
    - URL: https://simpy.readthedocs.io/
    - Versão: 4.0+
    - Uso: Simulador de tráfego com eventos (user arrival/departure)

### TensorFlow/Keras (Deep Learning)

15. **TensorFlow Documentation**
    - URL: https://www.tensorflow.org/
    - Versão: 2.13+
    - Uso: Treinar MLP model

### Python Libraries

16. **NumPy** — Cálculos numéricos
17. **Pandas** — Manipulação de dados
18. **Matplotlib/Seaborn** — Visualização
19. **Scikit-learn** — Metrics (Jain index, etc)

---

## 4. Tutoriais & Documentação O-RAN

### O-RAN Alliance

20. **O-RAN Architecture** (Official Specs)
    - URL: https://www.o-ran.org/
    - Documentação: TS, ICD (Interface Control Documents)
    - Relevância: Architecture, interfaces (O1, E2, A1)

21. **srsRAN Documentation**
    - URL: https://docs.srsran.com/
    - Ferramenta: Open-source RAN implementation
    - Inclui: Near-RT RIC, xApp tutorials

22. **OpenRAN Gym**
    - URL: https://openrangym.com/
    - Ferramenta: Framework para treinar RL agents em RAN
    - Inclui: ns-O-RAN integration, RL examples

---

## 5. Como Usar Essas Referências

### Para Implementação
```
→ Papers 1-3: Justificar escolha de RL/load balancing
→ Paper 4-6: Usar simulador (ns-3 ou adaptar SimPy)
→ Papers 11-12: Parâmetros realistas (PRBs, tráfego)
→ Ferramentas 14-19: Implementar código
```

### Para Escrita do Paper
```
Introdução (Background):
→ Papers 8-9: State-of-the-art em xApps
→ Papers 11-12: Standards 3GPP
→ Paper 13: Medições reais

Metodologia:
→ Papers 1-3: Justificar RL
→ Papers 4-6: Simulação
→ Paper 7: Latência realista

Experimentos:
→ Paper 13: Comparar com dados reais
→ Paper 1: Métricas similares

Resultados:
→ Papers 1, 10: Comparações com baseline
→ Paper 7: Análise de latência
```

### Para Discussão
```
Limitações:
→ Paper 4: Diferenças vs ns-3 simulator
→ Paper 6: Diferenças vs real deployment

Trabalho Futuro:
→ Paper 5: Migrar para OSC RIC real
→ Paper 2: Adicionar mobilidade
→ Paper 1: Usar GNN em vez de MLP
```

---

## 6. Citações Bibtex

```bibtex
@article{GRL2025,
  title={Graph Reinforcement Learning for QoS-Aware Load Balancing in Open Radio Access Networks},
  journal={IEEE},
  year={2025},
  url={https://arxiv.org/html/2504.19499}
}

@inproceedings{nsORAN2024,
  title={ns-O-RAN: Simulating O-RAN 5G Systems in ns-3},
  booktitle={Proceedings of CoNEXT},
  year={2024},
  url={https://dl.acm.org/doi/fullHtml/10.1145/3592149.3592161}
}

@article{3GPPTS38101,
  title={3GPP TS 38.101: NR Frequency Bands},
  organization={3GPP},
  year={2023}
}

@inproceedings{ChronoRAN2025,
  title={ChronoRAN: Analyzing Latency in 5G Systems},
  author={Maghsoudnia, A. and Gong, A.},
  institution={EPFL},
  year={2025},
  url={https://arxiv.org/pdf/2511.21277}
}
```

---

## 7. Onde Encontrar Papers

### Bases Académicas
- **ArXiv.org** — Preprints de pesquisa
- **IEEE Xplore** — Papers IEEE
- **ACM Digital Library** — Papers ACM
- **Springer Link** — Journals Springer
- **ResearchGate** — Pergunte autores por PDFs
- **Google Scholar** — Busca unificada

### Acesso Aberto
- Muitos papers 2024-2025 estão em arXiv
- Algumas universidades têm acesso IEEE/ACM
- UFPA pode ter acesso via biblioteca digital

---

## 8. Tópicos Para Pesquisa Futura

Se tiver tempo extra:

1. **Adicionar Mobilidade** → Paper 2, 8
2. **Usar GNN em vez de MLP** → Papers 1, 10
3. **Integrar com O-RAN Real** → Papers 5, 21-22
4. **Adicionar Múltiplas Bandas** → Paper 11
5. **Considerar Interferência Inter-Células** → Paper 9

---

**Versão:** 1.0  
**Data:** 2026-05-12  
**Total de Papers Revisados:** 22  
**Status:** ✅ Documentação Completa
