@echo off
REM Script para inicializar repositório Git e fazer upload para GitHub

echo.
echo ======================================
echo  ASSISTENTE DE VOZ - SETUP GITHUB
echo ======================================
echo.

REM Verificar se git está instalado
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERRO] Git não está instalado!
    echo Baixe em: https://git-scm.com/download/win
    pause
    exit /b 1
)

REM Inicializar repositório
echo [1/4] Inicializando repositório Git...
git init

REM Adicionar arquivos
echo [2/4] Adicionando arquivos...
git add .

REM Primeiro commit
echo [3/4] Fazendo primeiro commit...
git commit -m "Initial commit: Voice Assistant with Whisper and ChatGPT"

REM Instruções finais
echo.
echo [4/4] Próximos passos:
echo.
echo 1. Crie um repositório em https://github.com/new
echo    - Nome: assistente-voz-whisper-chatgpt
echo.
echo 2. Copie o comando de conexão remota e execute:
echo    git remote add origin https://github.com/SEU_USUARIO/assistente-voz-whisper-chatgpt.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo 3. Ou use este comando (substitua SEU_USUARIO):
for /f "delims=" %%A in ('whoami') do (
    set "user=%%A"
)
echo    git remote add origin https://github.com/SEU_USUARIO/assistente-voz-whisper-chatgpt.git
echo.
echo ======================================
echo Mais informações em: GITHUB_SETUP.md
echo ======================================
echo.
pause
