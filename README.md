# 🎙️ Assistente de Voz com Whisper e ChatGPT

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![OpenAI API](https://img.shields.io/badge/OpenAI-API-black)](https://openai.com)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen)]()

Um **assistente de voz simples e intuitivo** que utiliza a API do OpenAI para transcrever áudio (Whisper) e processar conversas com ChatGPT. Suporta entrada por voz ou texto com resposta sintetizada em áudio.

## 🎯 Características Principais

- 🎤 **Gravação de Áudio** - Captura áudio do microfone em tempo real
- 🔄 **Transcrição com Whisper** - Converte áudio em texto com alta precisão
- 💬 **ChatGPT Integration** - Processa conversas com histórico mantido
- 🔊 **Text-to-Speech** - Respostas em áudio sintetizado
- 📝 **Modo Texto** - Entrada por digitação também disponível
- 📚 **Histórico** - Mantém contexto de conversas

## 📋 Requisitos

- **Python** 3.8+
- **OpenAI API Key** (obtenha em https://platform.openai.com)
- **Microfone** funcionando (para modo voz)
- **Sistemas Operacionais**: Windows, macOS, Linux

## 🚀 Instalação

### 1. Clone ou crie a pasta do projeto
```bash
cd "c:\Users\Gleisson\Desktop\assistente gpt"
```

### 2. Crie um ambiente virtual (recomendado)
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Configure a chave da API
```bash
# Copie o arquivo .env.example para .env
copy .env.example .env

# Abra o arquivo .env e adicione sua chave OpenAI:
# OPENAI_API_KEY=sua_chave_aqui
```

## 📝 Como Obter a Chave da API

1. Acesse: https://platform.openai.com/account/api-keys
2. Faça login com sua conta OpenAI (crie uma se necessário)
3. Clique em "Create new secret key"
4. Copie a chave e adicione ao arquivo `.env`

## 🎯 Como Usar

Execute o assistente:
```bash
python voice_assistant.py
```

### Opções de Interação

1. **[1] Voz**: Grava seu áudio, transcreve com Whisper e processa com ChatGPT
2. **[2] Texto**: Digite sua pergunta diretamente
3. **[3] Sair**: Encerra o programa

## 🔧 Configurações Personalizáveis

Você pode ajustar no arquivo `voice_assistant.py`:

- **Duração da gravação** (linha ~87): `duration=10` (em segundos)
- **Velocidade de fala** (linha ~21): `self.engine.setProperty('rate', 150)`
- **Volume** (linha ~22): `self.engine.setProperty('volume', 0.9)`
- **Modelo ChatGPT** (linha ~138): `model="gpt-3.5-turbo"` (pode usar "gpt-4")
- **Temperatura** (linha ~141): `temperature=0.7` (criatividade da resposta)

## 📊 Estrutura do Projeto

```
assistente-gpt/
├── voice_assistant.py      # Script principal
├── requirements.txt        # Dependências
├── .env.example           # Arquivo de exemplo para chaves
├── .env                   # Arquivo com sua chave (NÃO ENVIAR PARA GIT!)
├── README.md              # Este arquivo
└── audio_temp/            # Pasta temporária para áudios
```

## ⚠️ Dicas Importantes

1. **Nunca compartilhe sua chave da API** - Mantenha o arquivo `.env` privado
2. **Custos**: A API do OpenAI é paga. Monitore seu uso em https://platform.openai.com/account/billing
3. **Áudio**: Fale claramente para melhor transcrição
4. **Conexão**: Você precisa de internet para usar a API

## 🐛 Troubleshooting

### Erro: "No module named 'openai'"
```bash
pip install -r requirements.txt
```

### Erro: "PortAudio not found"
- **Windows**: Install [PortAudio library](http://www.portaudio.com/)
- **Mac**: `brew install portaudio && pip install pyaudio`
- **Linux**: `sudo apt-get install portaudio19-dev`

### Sem som de saída
- Verifique o volume do seu PC
- Tente desativar o `pyttsx3` e use apenas texto

### Erro de API
- Verifique se sua chave está correta no `.env`
- Verifique se você tem créditos na conta OpenAI

## 🎓 Exemplos de Uso

```
🎤 Gravando... Fale agora!
📝 Você disse: "Qual é a capital da França?"
🤖 Assistente: "A capital da França é Paris..."
```

## 📚 Recursos Adicionais

- [Documentação da API OpenAI](https://platform.openai.com/docs)
- [Documentação Whisper](https://platform.openai.com/docs/guides/speech-to-text)
- [Documentação ChatGPT](https://platform.openai.com/docs/guides/gpt)

## 📄 Licença

Este projeto está licenciado sob a **MIT License** - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 🤝 Contribuindo

Contribuições são bem-vindas! Veja [CONTRIBUTING.md](CONTRIBUTING.md) para diretrizes.

## 📈 Roadmap

- [ ] Interface gráfica (Tkinter/PyQt)
- [ ] Suporte para GPT-4
- [ ] Histórico persistente em banco de dados
- [ ] Múltiplos idiomas
- [ ] API REST própria
- [ ] Integração com Discord

## 📞 Suporte

- 📖 Veja [SETUP.md](SETUP.md) para configuração detalhada
- 🔗 [Documentação OpenAI](https://platform.openai.com/docs)
- 💬 Abra uma [Issue](../../issues) para dúvidas

## ⭐ Gostou? Deixe uma Star!

Se este projeto foi útil para você, considere deixar uma estrela ⭐ - isto ajuda a comunidade a conhecer o projeto!

---

**Desenvolvido com ❤️ usando Whisper e ChatGPT**

[![Created](https://img.shields.io/badge/Created-April%202026-blue)]()
[![Maintained](https://img.shields.io/badge/Maintained%3F-yes-green)]()
[![Made with Python](https://img.shields.io/badge/Made%20with-Python-yellow)]()

