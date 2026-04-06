## ⚡ GUIA RÁPIDO DE CONFIGURAÇÃO

### Passo 1: Obter Chave API OpenAI
1. Acesse: https://platform.openai.com/account/api-keys
2. Clique em "Create new secret key"
3. Copie a chave gerada

### Passo 2: Configurar Arquivo .env
1. Copie o arquivo `.env.example` e renomeie para `.env`
2. Abra o arquivo `.env` e substitua:
   ```
   OPENAI_API_KEY=sua_chave_aqui
   ```
   Por sua chave real, exemplo:
   ```
   OPENAI_API_KEY=sk-ABC123XYZ...
   ```

### Passo 3: Instalar Dependências
Abra o PowerShell/CMD e execute:
```powershell
# Navegue até a pasta
cd "c:\Users\Gleisson\Desktop\assistente gpt"

# Crie ambiente virtual
python -m venv venv
venv\Scripts\activate

# Instale dependências
pip install -r requirements.txt
```

### Passo 4: Executar em Modo Simplificado (Recomendado Primeiro)
```powershell
python voice_assistant_simple.py
```

**Exemplo de uso:**
```
🎙️  ASSISTENTE DE VOZ - VERSÃO SIMPLIFICADA
👤 Você: Qual é a capital da França?
🤖 Assistente: A capital da França é Paris...
```

### Passo 5: Executar em Modo Completo com Voz (Depois)
```powershell
python voice_assistant.py
```

Escolha entre:
- [1] Voz (grava áudio do microfone)
- [2] Texto (digita a pergunta)
- [3] Sair

---

## 🆘 Solução de Problemas

| Erro | Solução |
|------|---------|
| `ModuleNotFoundError: No module named 'openai'` | Execute: `pip install -r requirements.txt` |
| `OPENAI_API_KEY not found` | Crie arquivo `.env` com sua chave (veja Passo 2) |
| `Invalid API key` | Verifique se a chave está correta no `.env` |
| Sem som | Verifique volume do PC ou comente linha de `self.speak()` |
| Erro de microfone | Instale PortAudio (veja README.md) |

---

## 💡 Próximos Passos

✅ **Mode simplificado (texto)** → Comece aqui!
✅ **Modo com voz** → Depois que funcionar o texto
✅ **Personalizações** → Ajuste velocidade, temperatura, etc.

Boa sorte! 🚀
