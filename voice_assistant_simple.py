"""
Versão simplificada do Assistente de Voz
Para usar, configure a chave API antes: set OPENAI_API_KEY=sua_chave
Ou crie um arquivo .env com: OPENAI_API_KEY=sua_chave
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

# Carregar variáveis de ambiente
load_dotenv()

# Configurar cliente OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def main():
    """Assistente de voz simplificado - apenas texto"""
    print("="*50)
    print("🎙️  ASSISTENTE DE VOZ - VERSÃO SIMPLIFICADA")
    print("="*50)
    print("(Apenas entrada de texto)")
    print("Digite 'sair' para encerrar\n")
    
    conversation_history = []
    
    while True:
        # Entrada do usuário
        user_input = input("👤 Você: ").strip()
        
        if user_input.lower() in ('sair', 'quit', 'exit'):
            print("\n👋 Até logo!")
            break
        
        if not user_input:
            print("⚠️  Digite algo para continuar.\n")
            continue
        
        try:
            # Adicionar mensagem do usuário
            conversation_history.append({
                "role": "user",
                "content": user_input
            })
            
            # Processar com ChatGPT
            print("\n🤖 Processando...")
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=conversation_history,
                max_tokens=300,
                temperature=0.7
            )
            
            # Obter resposta
            assistant_message = response.choices[0].message.content
            conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            print(f"🤖 Assistente: {assistant_message}\n")
        
        except Exception as e:
            print(f"❌ Erro: {e}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyError:
        print("❌ ERRO: OPENAI_API_KEY não configurada!")
        print("\nPara configurar:")
        print("1. Acesse: https://platform.openai.com/account/api-keys")
        print("2. Copie sua chave")
        print("3. Crie arquivo .env com: OPENAI_API_KEY=sua_chave")
