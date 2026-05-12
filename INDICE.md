# Índice de Documentação - Projeto Load Balancing com IA em O-RAN

**Data:** 2026-05-12  
**Disciplina:** Redes e Comunicação com Foco em IA  
**Equipe:** 4 pessoas, 2 semanas  
**Status:** ✅ Documentação Completa - Pronto para Implementação

---

## 📚 Documentos Principais

### 1. **README.md** (Comece aqui!)
- **O quê:** Visão geral do projeto
- **Pra quem:** Todos - leia primeiro
- **Tempo:** 5 minutos
- **Contém:** Objetivo, estrutura de docs, próximos passos

👉 **Leia se:** Quer entender em 5 min do que se trata

---

### 2. **ESPECIFICACAO.md** (Especificação Técnica)
- **O quê:** Definição completa do sistema
- **Pra quem:** Todos - referência técnica
- **Tempo:** 20 minutos
- **Contém:** Problema, solução, arquitetura, componentes, viabilidade

👉 **Leia se:** Quer entender tecnicamente o que vão fazer

---

### 3. **ARQUITETURA.md** (Componentes & Código)
- **O quê:** Detalhe de cada componente do sistema
- **Pra quem:** Especialmente P1 (simulator), P2 (IA)
- **Tempo:** 30 minutos
- **Contém:** Classes (Cell, User, RIC, xApp), código Python, fluxo SimPy

👉 **Leia se:** Vai implementar algum componente

---

### 4. **PARAMETROS_REALISTAS.md** (Valores Baseados em Papers)
- **O quê:** Parâmetros 5G/O-RAN realistas validados
- **Pra quem:** P1 (setup), P2 (modelos)
- **Tempo:** 20 minutos
- **Contém:** Bandwidth, PRBs, tráfego, latência com justificativas de papers

👉 **Leia se:** Quer entender por que os números são reais

---

### 5. **DADOS_SIMULACAO.md** (Como Gerar Dados)
- **O quê:** Step-by-step de geração/processamento de dados
- **Pra quem:** Especialmente P2 (treino IA), P3 (evaluation)
- **Tempo:** 25 minutos
- **Contém:** Fluxo de dados, exemplos concretos, código de processamento

👉 **Leia se:** Vai trabalhar com datasets/treino do modelo

---

### 6. **TIMELINE.md** (Plano de 2 Semanas)
- **O quê:** Divisão de trabalho dia-a-dia
- **Pra quem:** Especialmente leads (P1-P4)
- **Tempo:** 15 minutos
- **Contém:** Tarefas por dia, horas estimadas, checkpoints, backup plan

👉 **Leia se:** Quer saber quem faz o quê cada dia

---

### 7. **METRICAS.md** (O que Medir & Comparar)
- **O quê:** Todas as métricas a coletar e análise
- **Pra quem:** Especialmente P3 (evaluation), P4 (paper)
- **Tempo:** 20 minutos
- **Contém:** Load imbalance, fairness, throughput, comparação IA vs baseline

👉 **Leia se:** Vai avaliar e escrever resultados

---

### 8. **REFERENCIAS.md** (Papers & Fontes)
- **O quê:** Lista completa de papers utilizados
- **Pra quem:** P4 (escrita), todos (referências)
- **Tempo:** 10 minutos (referência rápida)
- **Contém:** 22 papers 2024-2025, como usá-los, citações BibTeX

👉 **Leia se:** Quer citar papers no paper ou aprofundar

---

## 🎯 Leitura por Perfil

### Para **Pessoa 1** (Simulador & RIC)
**Ordem recomendada:**
1. README.md (5 min)
2. ESPECIFICACAO.md (20 min)
3. ARQUITETURA.md (30 min) ← **IMPORTANTE**
4. PARAMETROS_REALISTAS.md (20 min)
5. TIMELINE.md (15 min)

**Total:** ~90 minutos antes de começar a codar

### Para **Pessoa 2** (Modelos IA & Treino)
**Ordem recomendada:**
1. README.md (5 min)
2. ESPECIFICACAO.md (20 min)
3. DADOS_SIMULACAO.md (25 min) ← **IMPORTANTE**
4. ARQUITETURA.md - seção AI (10 min)
5. PARAMETROS_REALISTAS.md (20 min)
6. TIMELINE.md (15 min)

**Total:** ~95 minutos antes de começar a codar

### Para **Pessoa 3** (Evaluation & Métricas)
**Ordem recomendada:**
1. README.md (5 min)
2. ESPECIFICACAO.md (20 min)
3. METRICAS.md (20 min) ← **IMPORTANTE**
4. DADOS_SIMULACAO.md - seção Validação (10 min)
5. TIMELINE.md (15 min)

**Total:** ~70 minutos antes de começar

### Para **Pessoa 4** (Paper & Documentação)
**Ordem recomendada:**
1. README.md (5 min)
2. ESPECIFICACAO.md (20 min)
3. REFERENCIAS.md (10 min) ← **IMPORTANTE**
4. METRICAS.md - seção Resultados (10 min)
5. TIMELINE.md - deadline sections (5 min)

**Total:** ~50 minutos antes de começar a escrever

---

## 📖 Navegação Rápida

### Por Tópico

**O que é O-RAN?**
→ ESPECIFICACAO.md seção 1-2, REFERENCIAS.md seção 4

**Como simular?**
→ ARQUITETURA.md seção 1-2, DADOS_SIMULACAO.md seção 1-6

**Quais parâmetros usar?**
→ PARAMETROS_REALISTAS.md

**Como treinar a IA?**
→ ARQUITETURA.md seção 3, DADOS_SIMULACAO.md seção 5-6

**Como medir sucesso?**
→ METRICAS.md

**Quem faz o quê?**
→ TIMELINE.md

**Que papers ler?**
→ REFERENCIAS.md

---

## ✅ Checklist de Leitura

**Antes da reunião de kick-off (todos):**
- [ ] README.md
- [ ] ESPECIFICACAO.md

**Antes de começar a codar (por pessoa):**
- [ ] Documentos do seu perfil (veja acima)

**Antes de integrar (P1-P3):**
- [ ] TIMELINE.md (inteiro)
- [ ] METRICAS.md (overview)

**Antes de escrever paper (P4):**
- [ ] METRICAS.md (inteiro)
- [ ] REFERENCIAS.md (inteiro)

---

## 📊 Estatísticas

```
Total de documentos:     8
Total de linhas:         ~1500
Total de palavras:       ~12.000
Tempo de leitura total:  ~3 horas
Tempo por pessoa:        ~1-2 horas (depende perfil)
```

---

## 🚀 Próximos Passos

1. **Hoje:** Todos leem README + ESPECIFICACAO
2. **Amanhã:** Reunião 30min - esclarecer dúvidas
3. **Após reunião:** Cada um lê docs do seu perfil
4. **Dia 1:** Começam a codar conforme TIMELINE

---

## 📞 Dúvidas?

**Sobre arquitetura geral?** → ESPECIFICACAO.md  
**Sobre meu código específico?** → ARQUITETURA.md  
**Sobre parâmetros?** → PARAMETROS_REALISTAS.md  
**Sobre dados?** → DADOS_SIMULACAO.md  
**Sobre timeline?** → TIMELINE.md  
**Sobre métricas?** → METRICAS.md  
**Sobre papers?** → REFERENCIAS.md  

---

## 🎓 Versioning

- **v1.0** (2026-05-12) — Documentação inicial completa
- Serão atualizados conforme descobertas durante implementação

---

**💡 Pro Tip:** Salve este arquivo em seus favoritos! É seu mapa para navegar toda a documentação.

