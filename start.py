"""Ponto de entrada principal"""

import sys
import time
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from samsung_connector import SamsungTVConnector, KEY_POWER, KEY_HOME, KEY_VOLUP, KEY_VOLDOWN, KEY_MUTE


def main():
    """Função principal"""
    if len(sys.argv) > 1:
        tv_ip = sys.argv[1]
    else:
        tv_ip = input("Digite o IP da TV Samsung (ex: 192.168.0.151): ").strip()
    
    if not tv_ip:
        print("❌ IP não fornecido. Saindo...")
        return
    
    print(f"\n{'='*60}")
    print(f"  Samsung TV Connector")
    print(f"{'='*60}")
    print(f"Conectando à TV em {tv_ip}...\n")
    
    tv = SamsungTVConnector(tv_ip, app_name="GilsaTest")
    wait_auth = input("Aguardar autorização da TV? (s/N): ").strip().lower() == 's'
    
    max_retries = 10 if wait_auth else 5
    connected = tv.connect(wait_for_auth=wait_auth, max_retries=max_retries)
    
    if not connected:
        print("\n⚠️  Não foi possível estabelecer conexão.")
        print("\nVerifique:")
        print("  - O IP está correto?")
        print("  - A TV está ligada e na mesma rede?")
        print("  - A TV tem Smart TV habilitada?")
        print("\n💡 Dica: Tente executar novamente e aceite na TV quando solicitado")
        return
    
    if tv.authorized:
        print("\n" + "="*60)
        print("✅ CONEXÃO ESTABELECIDA E AUTORIZADA!")
        print("="*60 + "\n")
    else:
        print("\n✅ Conexão estabelecida!")
        print("⚠️  Ainda não autorizada - alguns comandos podem não funcionar.\n")
    
    while True:
        print("\n" + "="*60)
        print("COMANDOS DISPONÍVEIS:")
        print("="*60)
        print("1. POWER (Liga/Desliga)")
        print("2. HOME")
        print("3. VOLUME UP")
        print("4. VOLUME DOWN")
        print("5. MUTE")
        print("0. Sair")
        print("="*60)
        
        escolha = input("\nEscolha um comando (0-5): ").strip()
        
        if escolha == "0":
            break
        elif escolha == "1":
            tv.send_key(KEY_POWER)
            print("✅ Comando POWER enviado")
        elif escolha == "2":
            tv.send_key(KEY_HOME)
            print("✅ Comando HOME enviado")
        elif escolha == "3":
            tv.send_key(KEY_VOLUP)
            print("✅ Comando VOLUME UP enviado")
        elif escolha == "4":
            tv.send_key(KEY_VOLDOWN)
            print("✅ Comando VOLUME DOWN enviado")
        elif escolha == "5":
            tv.send_key(KEY_MUTE)
            print("✅ Comando MUTE enviado")
        else:
            print("❌ Opção inválida!")
        
        time.sleep(0.5)
    
    tv.disconnect()
    print("\n✅ Desconectado. Até logo!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrompido pelo usuário. Saindo...")
    except Exception as e:
        print(f"\n❌ Erro: {e}")
        import traceback
        traceback.print_exc()
