# Guia Rápido para GitHub

## 📋 Checklist Antes de Fazer Upload

- [x] Arquivo `.gitignore` configurado
- [x] `.env` adicionado ao `.gitignore` (chaves não serão enviadas)
- [x] Arquivo `LICENSE` adicionado (MIT License)
- [x] README.md com instruções claras
- [x] SETUP.md com guia de configuração
- [x] CONTRIBUTING.md para contribuidores
- [x] CHANGELOG.md com histórico de versões

## 🚀 Passos para Upload no GitHub

### 1. Crie um repositório no GitHub
- Acesse: https://github.com/new
- Nome: `assistente-voz-whisper-chatgpt`
- Descrição: "Assistente de Voz com Whisper e ChatGPT"
- Deixe em branco (não inicie com README)
- Clique em "Create repository"

### 2. Inicialize o Git Localmente
```powershell
cd "c:\Users\Gleisson\Desktop\assistente gpt"

# Inicializar repositório
git init

# Adicionar todos os arquivos (exceto .env e pasta audio_temp)
git add .

# Primeiro commit
git commit -m "Initial commit: Voice Assistant with Whisper and ChatGPT"
```

### 3. Conectar ao Repositório Remoto
```powershell
# Substitua USUARIO pelo seu usuário GitHub
git remote add origin https://github.com/USUARIO/assistente-voz-whisper-chatgpt.git

# Renomear branch principal (se necessário)
git branch -M main

# Fazer upload
git push -u origin main
```

## 📊 Estrutura do Repositório

```
assistente-voz-whisper-chatgpt/
├── README.md                 # Documentação principal
├── LICENSE                   # Licença MIT
├── SETUP.md                  # Guia de setup
├── CONTRIBUTING.md           # Como contribuir
├── CHANGELOG.md              # Histórico de versões
├── .gitignore               # Arquivos ignorados pelo Git
├── requirements.txt         # Dependências Python
├── .env.example             # Exemplo de arquivo .env
├── voice_assistant.py       # Assistente completo com voz
├── voice_assistant_simple.py # Versão simplificada
└── audio_temp/              # Arquivos temporários (ignorado)
```

## 🔐 Segurança

✅ **Nunca será enviado para GitHub:**
- `.env` (chave da API)
- `audio_temp/` (arquivos temporários)
- `__pycache__/` (arquivos compilados)
- `venv/` (ambiente virtual)

## 📱 Botão "Use this template" (Opcional)

Para permitir que outros usem sua repo como template:
1. Acesse as configurações do repositório
2. Abra **Template repository**
3. Marque a caixa **Make this repository a template**

## 📌 Badges para README (Opcional)

Adicione ao seu README.md para melhorar a aparência:

```markdown
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![OpenAI](https://img.shields.io/badge/OpenAI-API-black)
```

## 🤝 Próximos Passos

1. ✅ Upload inicial no GitHub
2. 📝 Adicionar descrição e links no perfil GitHub
3. ⭐ Marque como favorito (star)
4. 🔗 Compartilhe com amigos
5. 📢 Considere adicionar em portfólio

## 📚 Recursos Úteis

- [Git Basics](https://git-scm.com/book/pt-BR/v2/Começando-Noções-Básicas-de-Git)
- [GitHub Docs](https://docs.github.com/)
- [Markdown Guide](https://www.markdownguide.org/)

---

**Dúvidas? Abra uma Issue no repositório!** 🎉
