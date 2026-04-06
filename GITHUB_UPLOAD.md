# 📱 Como Fazer Upload para GitHub - Passo a Passo

## Opção 1: Usando Scripts Automáticos (Recomendado)

### Windows (PowerShell)
```powershell
cd "c:\Users\Gleisson\Desktop\assistente gpt"
.\init_github.bat
```

### Mac/Linux
```bash
cd ~/Desktop/assistente\ gpt
chmod +x init_github.sh
./init_github.sh
```

---

## Opção 2: Manual (Passo a Passo)

### 1️⃣ Crie o Repositório no GitHub

1. Acesse: https://github.com/new
2. Preencha:
   - **Repository name**: `assistente-voz-whisper-chatgpt`
   - **Description**: Assistente de Voz com Whisper e ChatGPT
   - **Visibility**: Public (para mostrar para outros)
3. Deixe desmarcado: "Initialize this repository with..."
4. Clique: **Create repository**

### 2️⃣ Prepare o Repositório Local

```powershell
# Navegue até a pasta
cd "c:\Users\Gleisson\Desktop\assistente gpt"

# Inicialize o Git
git init

# Adicione todos os arquivos (.gitignore vai excluir .env e outros)
git add .

# Faça o primeiro commit
git commit -m "Initial commit: Voice Assistant with Whisper and ChatGPT"
```

### 3️⃣ Conecte ao GitHub

```powershell
# SUBSTITUA USUARIO pelo seu usuário GitHub
git remote add origin https://github.com/USUARIO/assistente-voz-whisper-chatgpt.git

# Renomeie a branch para 'main' (GitHub padrão)
git branch -M main

# Faça o push para GitHub
git push -u origin main
```

### 4️⃣ Pronto! 🎉

Seu repositório está no GitHub!

---

## 🔄 Próximos Commits

Depois do primeiro setup, para fazer novos commits:

```powershell
# Fazer alterações nos arquivos...

# Adicionar mudanças
git add .

# Commit com mensagem descritiva
git commit -m "Descrição clara do que foi alterado"

# Push para GitHub
git push origin main
```

---

## 📊 Úteis Git Commands

```powershell
# Ver status
git status

# Ver histórico de commits
git log --oneline

# Ver diferenças
git diff

# Desfazer último commit (antes de push)
git reset --soft HEAD~1

# Ver repositórios remotos
git remote -v
```

---

## 🆘 Troubleshooting

### Erro: "Git not found"
- Git não está instalado: https://git-scm.com/download

### Erro: "Permission denied"
- Chave SSH não configurada: https://docs.github.com/en/authentication/connecting-to-github-with-ssh

### Erro: "fatal: origin already exists"
```powershell
git remote remove origin
git remote add origin https://github.com/USUARIO/seu-repo.git
```

### Erro: "fatal: Permission to ... denied"
- Verifique credenciais: https://docs.github.com/en/authentication

---

## 📌 Checklist Final

- [ ] Repositório criado no GitHub
- [ ] `.gitignore` configurado (não envia `.env`, `venv/`, etc)
- [ ] README.md atualizado
- [ ] `git init` executado
- [ ] `git add .` executado
- [ ] `git commit` com mensagem
- [ ] `git remote add origin https://...`
- [ ] `git push -u origin main`
- [ ] Repositório visível em GitHub ✅

---

## 🎓 Recursos

- [Git Basics](https://git-scm.com/book/pt-BR/v2)
- [GitHub Hello World](https://guides.github.com/activities/hello-world/)
- [SSH Setup](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)

**Dúvidas? Abra uma Issue quando o repo estiver no GitHub!** 🚀
