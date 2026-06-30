import os
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
import ctypes
import pyautogui

pyautogui.FAILSAFE = True


def exibir_aviso_loja(codigo_loja):
    mensagem = (
        f"O processo da loja {codigo_loja} foi enviado.\n\n"
        "Aguarde o sistema terminar. Quando o RMS estiver pronto para a próxima, clique em OK."
    )
    titulo = "Controle de Fluxo - Automação"
    resposta = ctypes.windll.user32.MessageBoxW(
        0, mensagem, titulo, 0x40000 | 0x1 | 0x40
    )
    return resposta


def carregar_banco_de_lojas():
    desktop_path = Path.home() / "Desktop"
    arquivo_loja_path = desktop_path / "loja.txt"

    if not arquivo_loja_path.exists():
        print(f"\n[ERRO] O arquivo loja.txt não foi encontrado em: {arquivo_loja_path}")
        ctypes.windll.user32.MessageBoxW(0, "Arquivo loja.txt não encontrado no Desktop!", "Erro de Arquivo", 0x10)
        return None

    banco_lojas = {}
    with open(arquivo_loja_path, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha_limpa = linha.strip()
            if not linha_limpa:
                continue
            
            if "-" in linha_limpa:
                partes = linha_limpa.split("-")
                numero_base = partes[0].strip()  
                banco_lojas[numero_base] = linha_limpa  
            else:
                banco_lojas[linha_limpa] = linha_limpa

    return banco_lojas


def obter_lista_lojas(banco_lojas):
    print("=" * 50)
    print("           CONFIGURAÇÃO DA AUTOMAÇÃO")
    print("=" * 50)
    print("[1] - Rodar para TODAS as lojas do arquivo 'loja.txt'")
    print("[2] - Digitar os números das lojas manualmente (sem dígito)")
    print("[0] - Sair do programa")
    print("=" * 50)
    
    opcao = input("Escolha uma opção: ").strip()
    
    if opcao == "1":
        return list(banco_lojas.values())

    elif opcao == "2":
        entrada = input("\nDigite apenas os números das lojas separados por espaço (ex: 1 3 702): ").strip()
        numeros_digitados = [n.strip() for n in entrada.split() if n.strip()]
        
        lojas_finais = []
        for num in numeros_digitados:
            if num in banco_lojas:
                lojas_finais.append(banco_lojas[num])
            else:
                print(f"[AVISO] A loja '{num}' não foi encontrada no arquivo loja.txt! Ela será pulada.")
        
        if not lojas_finais:
            print("[ERRO] Nenhuma loja válida encontrada para processar.")
            return None
        return lojas_finais

    elif opcao == "0":
        print("\nSaindo... Até mais!")
        sys.exit()
    else:
        print("\nOpção inválida! Reinicie o programa.")
        return None


def obter_data_filtro():
    """Pergunta ao usuário se ele quer usar a data de hoje ou de ontem"""
    print("\n" + "=" * 50)
    print("               SELEÇÃO DE DATA")
    print("=" * 50)
    print("[1] - Usar a data de HOJE")
    print("[2] - Usar a data de ONTEM")
    print("=" * 50)
    
    escolha = input("Escolha uma opção de data: ").strip()
    
    if escolha == "1":
        data_calculada = datetime.now().strftime("%d%m%y")
        print(f"[OK] Data selecionada (Hoje): {data_calculada}")
        return data_calculada
    elif escolha == "2":
        ontem = datetime.now() - timedelta(days=1)
        data_calculada = ontem.strftime("%d%m%y")
        print(f"[OK] Data selecionada (Ontem): {data_calculada}")
        return data_calculada
    else:
        print("[AVISO] Opção inválida. Usando a data de HOJE por padrão.")
        return datetime.now().strftime("%d%m%y")


def automatizar_rms():
    # 1. Carrega as lojas do arquivo
    banco_lojas = carregar_banco_de_lojas()
    if not banco_lojas:
        return

    # 2. Seleciona as lojas
    lojas = obter_lista_lojas(banco_lojas)
    if not lojas:
        return

    # 3. NOVO: Seleciona se quer a data de hoje ou de ontem
    data_filtro = obter_data_filtro()

    print(f"\n[PRONTO] {len(lojas)} lojas serão processadas com a data {data_filtro}.")
    input("Pressione ENTER no terminal para iniciar a automação...")

    # --- ABERTURA DO RMS VIA RDP ---
    print("\nIniciando o RMS...")
    try:
        os.startfile(r"C:\Users\gfsantana\Downloads\RMS.rdp")
    except Exception as e:
        print(f"[ERRO] Não foi possível abrir o executável do RMS: {e}")
        return

    time.sleep(10)

    # Login
    pyautogui.doubleClick(x=463, y=297)
    pyautogui.write("gfsantan")
    time.sleep(0.5)
    pyautogui.click(x=428, y=341)
    pyautogui.write("Zs1403@@")
    time.sleep(0.5)
    pyautogui.click(x=657, y=337)
    pyautogui.write("z")
    time.sleep(0.5)
    pyautogui.doubleClick(x=942, y=443)

    print("Aguardando carregamento do sistema...")
    time.sleep(5)

    # Navegação inicial
    pyautogui.doubleClick(x=65, y=157)
    time.sleep(1.5)
    pyautogui.doubleClick(x=93, y=209)
    time.sleep(1)
    pyautogui.click(x=1021, y=246)
    time.sleep(1)

    # Status nao atualizado
    pyautogui.write('n')
    time.sleep(2)

    # --- LOOPING DAS LOJAS ---
    for i, loja_com_hifen in enumerate(lojas):
        loja_limpa_para_rms = loja_com_hifen.replace("-", "")

        print(f"\n[{i+1}/{len(lojas)}] Processando Loja: {loja_com_hifen} (Digitando no RMS: {loja_limpa_para_rms})")

        pyautogui.doubleClick(x=411, y=160)
        time.sleep(1)

        pyautogui.press('delete', presses=5, interval=0.05)
        # Pressiona a tecla BACKSPACE 10 vezes (apaga o que está à esquerda)
        pyautogui.press('backspace', presses=5, interval=0.05)
        time.sleep(0.5)
        

        pyautogui.write(loja_limpa_para_rms)
        time.sleep(1)

        pyautogui.press('enter')
        time.sleep(1)

        # --- AQUI: Injeta a data escolhida no menu (hoje ou ontem) ---
        pyautogui.write(data_filtro)
        time.sleep(1)

        pyautogui.press('enter')
        time.sleep(1)

        pyautogui.write('500')
        time.sleep(1)

        pyautogui.press('enter')
        time.sleep(0.5)
        pyautogui.press('enter')
        time.sleep(0.5)
        pyautogui.press('enter')
        time.sleep(0.5)
        pyautogui.press('enter')
        time.sleep(0.5)
        
        # pyautogui.press('f8')
        # time.sleep(1)
        
        # pyautogui.press('enter')
        # time.sleep(1)

        print("Executando Shift + F5...")
        pyautogui.hotkey('shift', 'f5')
        
        print("Aguardando 5 segundos de segurança...")
        time.sleep(5)

        pyautogui.press('f3')

        # Pausa Inteligente
        acao_usuario = exibir_aviso_loja(loja_com_hifen)
        if acao_usuario == 2:
            print("\nAutomação cancelada pelo usuário.")
            break

    print("\n[FIM] O script finalizou a lista de lojas com sucesso!")


if __name__ == "__main__":
    automatizar_rms()