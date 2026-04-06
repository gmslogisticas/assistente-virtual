import os
import json
import threading
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
import pyttsx3
import sounddevice as sd
import numpy as np
import wave

# Carregar variáveis de ambiente
load_dotenv()

class VoiceAssistant:
    def __init__(self):
        """Inicializa o assistente de voz"""
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)  # Velocidade de fala
        self.engine.setProperty('volume', 0.9)  # Volume
        
        # Histórico de conversa
        self.conversation_history = []
        self.audio_dir = Path("audio_temp")
        self.audio_dir.mkdir(exist_ok=True)
        
        print("✓ Assistente de Voz inicializado com sucesso!")
        self.speak("Assistente de voz pronto. Como posso ajudá-lo?")
    
    def record_audio(self, duration=5, sample_rate=16000):
        """
        Grava áudio do microfone
        Args:
            duration: Duração da gravação em segundos
            sample_rate: Taxa de amostragem
        Returns:
            Caminho do arquivo de áudio
        """
        print(f"\n🎤 Gravando por {duration} segundos... Fale agora!")
        
        try:
            # Gravar áudio
            audio_data = sd.rec(int(duration * sample_rate), 
                               samplerate=sample_rate, 
                               channels=1, 
                               dtype=np.int16)
            sd.wait()
            
            # Salvar em arquivo WAV
            audio_file = self.audio_dir / "temp_audio.wav"
            with wave.open(str(audio_file), 'wb') as wav_file:
                wav_file.setnchannels(1)
                wav_file.setsampwidth(2)
                wav_file.setframerate(sample_rate)
                wav_file.writeframes(audio_data.tobytes())
            
            print("✓ Áudio gravado com sucesso!")
            return str(audio_file)
        
        except Exception as e:
            print(f"✗ Erro ao gravar áudio: {e}")
            return None
    
    def transcribe_audio(self, audio_path):
        """
        Transcreve áudio para texto usando Whisper
        Args:
            audio_path: Caminho do arquivo de áudio
        Returns:
            Texto transcrito
        """
        try:
            print("🔄 Transcrevendo áudio...")
            with open(audio_path, 'rb') as audio_file:
                transcript = self.client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file
                )
            
            text = transcript.text
            print(f"📝 Você disse: {text}")
            return text
        
        except Exception as e:
            print(f"✗ Erro ao transcrever áudio: {e}")
            return None
    
    def chat_with_gpt(self, user_message):
        """
        Envia mensagem para ChatGPT e obtém resposta
        Args:
            user_message: Mensagem do usuário
        Returns:
            Resposta do assistente
        """
        try:
            # Adicionar mensagem do usuário ao histórico
            self.conversation_history.append({
                "role": "user",
                "content": user_message
            })
            
            print("🤖 Processando resposta...")
            
            # Chamar API do ChatGPT
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=self.conversation_history,
                max_tokens=500,
                temperature=0.7
            )
            
            assistant_message = response.choices[0].message.content
            
            # Adicionar resposta ao histórico
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            print(f"🤖 Assistente: {assistant_message}")
            return assistant_message
        
        except Exception as e:
            print(f"✗ Erro ao processar com ChatGPT: {e}")
            return None
    
    def speak(self, text):
        """
        Converte texto em fala
        Args:
            text: Texto a ser falado
        """
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"✗ Erro ao converter texto em fala: {e}")
    
    def delete_audio(self, audio_path):
        """Remove arquivo de áudio temporário"""
        try:
            if os.path.exists(audio_path):
                os.remove(audio_path)
        except Exception as e:
            print(f"Aviso: Não foi possível deletar {audio_path}: {e}")
    
    def run(self):
        """Loop principal do assistente"""
        print("\n" + "="*50)
        print("🎙️  ASSISTENTE DE VOZ COM WHISPER E CHATGPT")
        print("="*50)
        print("Digite 'sair' ou 'quit' para encerrar\n")
        
        while True:
            try:
                # Opção 1: Entrada por voz
                choice = input("\n[1] Voz | [2] Texto | [3] Sair: ").strip().lower()
                
                if choice == '3' or choice == 'sair' or choice == 'quit':
                    print("\n👋 Até logo! Assistente desligado.")
                    self.speak("Até logo! Foi um prazer ajudá-lo.")
                    break
                
                elif choice == '1' or choice == 'voz':
                    # Input por voz
                    audio_path = self.record_audio(duration=10)
                    
                    if audio_path:
                        user_text = self.transcribe_audio(audio_path)
                        self.delete_audio(audio_path)
                        
                        if user_text:
                            response = self.chat_with_gpt(user_text)
                            if response:
                                self.speak(response)
                
                elif choice == '2' or choice == 'texto':
                    # Input por texto
                    user_text = input("\n💬 Digite sua pergunta: ").strip()
                    if user_text:
                        response = self.chat_with_gpt(user_text)
                        if response:
                            self.speak(response)
                
                else:
                    print("❌ Opção inválida. Tente novamente.")
            
            except KeyboardInterrupt:
                print("\n\n👋 Assistente interrompido pelo usuário.")
                break
            except Exception as e:
                print(f"✗ Erro inesperado: {e}")
                continue

def main():
    """Função principal"""
    try:
        assistant = VoiceAssistant()
        assistant.run()
    except KeyError:
        print("❌ ERRO: Variável OPENAI_API_KEY não encontrada!")
        print("📋 Siga os passos:")
        print("1. Copie o arquivo .env.example para .env")
        print("2. Adicione sua chave da API OpenAI no arquivo .env")
        print("3. Execute novamente")
    except Exception as e:
        print(f"❌ Erro ao inicializar: {e}")

if __name__ == "__main__":
    main()
