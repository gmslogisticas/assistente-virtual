#!/bin/bash
# Script para inicializar repositório Git e fazer upload para GitHub (Mac/Linux)

echo ""
echo "======================================"
echo " ASSISTENTE DE VOZ - SETUP GITHUB"
echo "======================================"
echo ""

# Verificar se git está instalado
if ! command -v git &> /dev/null; then
    echo "[ERRO] Git não está instalado!"
    echo "Instale com: brew install git (Mac) ou apt-get install git (Linux)"
    exit 1
fi

# Inicializar repositório
echo "[1/4] Inicializando repositório Git..."
git init

# Adicionar arquivos
echo "[2/4] Adicionando arquivos..."
git add .

# Primeiro commit
echo "[3/4] Fazendo primeiro commit..."
git commit -m "Initial commit: Voice Assistant with Whisper and ChatGPT"

# Instruções finais
echo ""
echo "[4/4] Próximos passos:"
echo ""
echo "1. Crie um repositório em https://github.com/new"
echo "   - Nome: assistente-voz-whisper-chatgpt"
echo ""
echo "2. Copie o comando de conexão remota e execute:"
echo "   git remote add origin https://github.com/SEU_USUARIO/assistente-voz-whisper-chatgpt.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "======================================"
echo "Mais informações em: GITHUB_SETUP.md"
echo "======================================"
echo ""
