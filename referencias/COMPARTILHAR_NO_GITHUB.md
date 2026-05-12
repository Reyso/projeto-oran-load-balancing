# 📤 Como Compartilhar Este Projeto no GitHub

Seu repositório local está pronto! Agora vamos colocá-lo no GitHub para você e seus colegas poderem colaborar.

---

## ⚡ Opção 1: Criar Repo via GitHub Web (Recomendado)

### Passo 1: Acesse GitHub.com
```
https://github.com/new
```

### Passo 2: Preencha os Dados
```
Repository name:          projeto-oran-load-balancing
Description:              Load Balancing with IA in O-RAN (5G)
                         Mestrado UFPA 2026.1
Visibility:               Public (para colegas acessarem)
Initialize repository:    NÃO marque (você já tem commits locais)
```

### Passo 3: Clique "Create repository"

Você verá algo como:
```
…or push an existing repository from the command line

git remote add origin https://github.com/SEU_USER/projeto-oran-load-balancing.git
git branch -M main
git push -u origin main
```

---

## ⚡ Passo 4: Execute Esses Comandos (No seu terminal)

```bash
# Saia do diretório e volte pro raiz:
cd /media/rey/bk/UFPA/Mestrado/2026.1/Redes_comunicacao/projeto-oran-load-balancing/

# Configure seu usuário git (se não fez ainda):
git config --global user.name "Seu Nome"
git config --global user.email "seu.email@example.com"

# Adicione o remote (substitua SEU_USER pelo seu usuário GitHub):
git remote add origin https://github.com/SEU_USER/projeto-oran-load-balancing.git

# Renomeie a branch pra "main" (padrão moderno):
git branch -M main

# Push para o GitHub:
git push -u origin main

# Pronto! Seu código está no GitHub
```

---

## 🔑 Possíveis Problemas

### Erro: "fatal: could not read Username"
**Solução:** Use token de acesso em vez de senha
1. GitHub → Settings → Developer settings → Personal access tokens
2. Crie um token com permissão `repo`
3. Ao pedir senha, use o token

### Erro: "Permission denied (publickey)"
**Solução:** Configure SSH
```bash
ssh-keygen -t ed25519 -C "seu.email@gmail.com"
# Depois adicione a chave pública em GitHub → Settings → SSH Keys
```

---

## ✅ Verificar se Funcionou

```bash
# Acesse seu repositório em:
https://github.com/SEU_USER/projeto-oran-load-balancing

# Você deve ver:
- Documentação (INICIO_AQUI.md, README.md, etc)
- Commit inicial com todos os arquivos
- Branch "main"
```

---

## 👥 Compartilhar com Seus Colegas

### Opção A: Dar Acesso Completo (Colaboradores)
1. Repository → Settings → Collaborators → Add people
2. Digite o email/username de cada colega
3. Eles receberão convite

### Opção B: Apenas Leitura (Público)
- Deixe "Public" e qualquer pessoa pode clonar
- Seus colegas usam:
  ```bash
  git clone https://github.com/SEU_USER/projeto-oran-load-balancing.git
  ```

---

## 🚀 Para Seus Colegas Começarem

**Compartilhe com eles isto:**

```
Repositório do Projeto: https://github.com/SEU_USER/projeto-oran-load-balancing

Para clonar:
git clone https://github.com/SEU_USER/projeto-oran-load-balancing.git
cd projeto-oran-load-balancing

Leia em ordem:
1. INICIO_AQUI.md (2 min)
2. README.md (5 min)
3. ESPECIFICACAO.md (20 min)

Depois reúnam para esclarecer dúvidas!
```

---

## 📋 Workflow Recomendado Para Colaboração

### Cada Colega Cria Sua Branch

```bash
# P1 (Simulator):
git checkout -b p1-simulator
# ... trabalha ...
git add .
git commit -m "feat: implement Cell and User classes"
git push origin p1-simulator

# P2 (IA):
git checkout -b p2-ai-models
# ... trabalha ...

# P3 (Evaluation):
git checkout -b p3-evaluation
# ... trabalha ...

# P4 (Paper):
git checkout -b p4-paper
# ... trabalha ...
```

### Depois Fazem Pull Request (PR)

```bash
# No GitHub: Pull Requests → New Pull Request
# Compare: p1-simulator → main
# Descrição: "Add Cell and User simulator classes"
# Clique "Create Pull Request"

# Depois de review: "Merge Pull Request"
```

---

## 🎯 Estrutura de Branches

```
main (documentação + integração final)
├── p1-simulator (Pessoa 1)
├── p2-ai-models (Pessoa 2)
├── p3-evaluation (Pessoa 3)
└── p4-paper (Pessoa 4)
```

---

## 💾 Fazer Commits Bons

```bash
# ✅ BOM:
git commit -m "feat: implement load balancer MLP model"
git commit -m "fix: correct fairness calculation"
git commit -m "docs: add training instructions"

# ❌ RUIM:
git commit -m "fix bug"
git commit -m "updated stuff"
git commit -m "zzz"
```

---

## 🔄 Sincronizar Com o Remote

```bash
# Trazer atualizações do GitHub:
git pull origin main

# Enviar suas mudanças:
git push origin main

# Ver branches remotas:
git branch -a
```

---

## 📊 GitHub Stats Úteis

Uma vez no GitHub, vocês terão:
- ✅ **Insights** — Contribuições por pessoa
- ✅ **Issues** — Tarefas/bugs
- ✅ **Pull Requests** — Code review
- ✅ **Commits** — Histórico de trabalho
- ✅ **Wiki** (opcional) — Documentação extra

---

## ✨ Dica Pro

Adicione um arquivo `.github/workflows/` para CI/CD (opcional, mas profissional):
```
.github/workflows/
└── tests.yml  (roda testes automaticamente a cada push)
```

Isso vocês fazem depois de ter código pronto.

---

## 📞 Próximo Passo

**Após colocar no GitHub e seus colegas clonarem:**

1. Todos fazem: `git pull origin main`
2. Reúnem para 30min (confirmam entendimento)
3. Cada um cria sua branch conforme TIMELINE.md
4. Começam a codar! 🚀

---

**Status:** Repositório local pronto, basta fazer push!

Quer ajuda com algum comando? Pode me chamar! 💪
