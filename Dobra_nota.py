import os
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
import ctypes
import pyautogui

pyautogui.FAILSAFE = True

# Dicionário de conversão de lojas (Número Base -> Número com Hífen)
MAPA_LOJAS_COMPLETO = {
    "1": "1-9", "3": "3-5", "4": "4-3", "5": "5-1", "6": "6-0", "7": "7-8", "8": "8-6", "9": "9-4", "10": "10-8",
    "11": "11-6", "12": "12-4", "13": "13-2", "14": "14-0", "15": "15-9", "17": "17-5", "18": "18-3", "19": "19-1",
    "20": "20-5", "21": "21-3", "22": "22-1", "23": "23-0", "25": "25-6", "26": "26-4", "27": "27-2", "28": "28-0",
    "29": "29-9", "30": "30-2", "31": "31-0", "32": "32-9", "33": "33-7", "34": "34-5", "35": "35-3", "36": "36-1",
    "37": "37-0", "38": "38-8", "39": "39-6", "40": "40-0", "41": "41-8", "42": "42-6", "43": "43-4", "44": "44-2",
    "45": "45-0", "46": "46-9", "48": "48-5", "700": "700-5", "702": "702-1", "1129": "1129-0"
}


def aguardar_imagem_na_tela(caminho_imagem, timeout=45):
    """
    Fica procurando uma imagem na tela. 
    Retorna True se achar a imagem a tempo.
    Retorna False se estourar o tempo limite (Timeout).
    """
    print(f"   [Procurando] Aguardando a imagem '{caminho_imagem}'...")
    tempo_inicial = time.time()
    
    while True:
        try:
            # Procura a imagem na tela (necessita da biblioteca opencv-python para o confidence)
            posicao = pyautogui.locateOnScreen(caminho_imagem, confidence=0.8)
            if posicao is not None:
                print("   [OK] Imagem detectada com sucesso!")
                time.sleep(0.5)
                return True
        except Exception:
            # Fallback caso o opencv-python não esteja instalado no ambiente
            try:
                posicao = pyautogui.locateOnScreen(caminho_imagem)
                if posicao is not None:
                    print("   [OK] Imagem detectada com sucesso!")
                    time.sleep(0.5)
                    return True
            except Exception as e:
                print(f"[ERRO TÉCNICO] Falha ao ler pixels do monitor: {e}")
                return False

        # Verifica se o tempo limite estourou
        if time.time() - tempo_inicial > timeout:
            return False
            
        time.sleep(0.5)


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


def obtener_lista_lojas():
    print("=" * 50)
    print("           CONFIGURAÇÃO DA AUTOMAÇÃO")
    print("=" * 50)
    print("[1] - Rodar para TODAS as lojas do MAPA DO SISTEMA")
    print("[2] - Digitar os números das lojas manualmente (sem dígito)")
    print("[0] - Sair do programa")
    print("=" * 50)
    
    opcao = input("Escolha uma opção: ").strip()
    
    if opcao == "1":
        return list(MAPA_LOJAS_COMPLETO.values())

    elif opcao == "2":
        entrada = input("\nDigite apenas os números das lojas separados por espaço (ex: 1 3 702): ").strip()
        numeros_digitados = [n.strip() for n in entrada.split() if n.strip()]
        
        lojas_finais = []
        for num in numeros_digitados:
            if num in MAPA_LOJAS_COMPLETO:
                lojas_finais.append(MAPA_LOJAS_COMPLETO[num])
            else:
                print(f"[AVISO] A loja '{num}' não foi encontrada no mapa do sistema! Pulada.")
        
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
    lojas = obtener_lista_lojas()
    if not lojas:
        return

    data_filtro = obter_data_filtro()

    # --- OPÇÕES AVANÇADAS DE FLUXO ---
    print("\n" + "=" * 50)
    print("         OPÇÕES AVANÇADAS DE FLUXO")
    print("=" * 50)
    
    loja_inicio = input("Deseja começar a partir de uma loja específica? (Digite o número ou deixe em BRANCO): ").strip()
    if loja_inicio:
        encontrou = False
        for idx, lj in enumerate(lojas):
            num_base = lj.split("-")[0].strip()
            if num_base == loja_inicio:
                lojas = lojas[idx:]
                encontrou = True
                print(f"[OK] A lista começará a partir da loja: {lj}")
                break
        if not encontrou:
            print(f"[AVISO] Loja '{loja_inicio}' não localizada na lista. Mantendo ordem padrão.")

    ordem_inversa = input("Deseja processar a lista de TRÁS PARA FRENTE? (S para Sim / Outra tecla para Não): ").strip().upper()
    if ordem_inversa == "S":
        lojas.reverse()
        print("[OK] Lista invertida!")

    retiradas_input = input("Digite o número das lojas que deseja RETIRAR do procedimento (separadas por espaço): ").strip()
    lojas_para_retirar = [num.strip() for num in retiradas_input.split() if num.strip()]
    if lojas_para_retirar:
        print(f"[OK] As lojas {lojas_para_retirar} usarão o comando F10 (Retirada) em vez de F8.")

    print(f"\n[PRONTO] {len(lojas)} lojas serão processadas no total.")
    print("[DICA] Certifique-se de que o arquivo 'notas_dobradas.png' está na mesma pasta deste script.")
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

    # Lista de agendas
    lista_agendas = ["909", "929", "73", "8"]

    pyautogui.doubleClick(x=411, y=160)
    time.sleep(1)

    pyautogui.hotkey("shift", "F2")
    time.sleep(1)

    # --- LOOPING DAS LOJAS ---
    for i, loja_com_hifen in enumerate(lojas):
        numero_base_loja = loja_com_hifen.split("-")[0].strip()
        loja_limpa_para_rms = loja_com_hifen.replace("-", "")
        
        eh_retirada = numero_base_loja in lojas_para_retirar

        if eh_retirada:
            print(f"\n[{i+1}/{len(lojas)}] MODO RETIRADA (F10) -> Loja: {loja_com_hifen}")
        else:
            print(f"\n[{i+1}/{len(lojas)}] MODO PADRÃO (F8) -> Loja: {loja_com_hifen}")

        # --- LOOPING INTERNO DAS AGENDAS ---
        for agenda in lista_agendas:
            print(f"   -> Executando Agenda: {agenda} para a loja {loja_limpa_para_rms}")

            # Seleciona/limpa e digita a loja
            pyautogui.doubleClick(x=346, y=133)
            pyautogui.press('delete', presses=5, interval=0.02)
            pyautogui.press('backspace', presses=5, interval=0.02)
            time.sleep(1)
            pyautogui.write(loja_limpa_para_rms)
            time.sleep(0.5)

            pyautogui.press("tab")
            time.sleep(1)

            # Digita a agenda corrente
            pyautogui.write(agenda)
            time.sleep(1)

            pyautogui.press("tab")
            time.sleep(1)

            # Digita a data selecionada
            pyautogui.write(data_filtro)
            time.sleep(1)

            pyautogui.press("enter")
            time.sleep(1)

            # --- FLUXO DE DECISÃO: RETIRADA vs PADRÃO ---
            if eh_retirada:
                pyautogui.press("F10")
                time.sleep(1.5)
                pyautogui.press("enter")
                time.sleep(1.5)
            else:
                pyautogui.press("F8")
                time.sleep(1)

                pyautogui.press("F4")
                time.sleep(1)

                # --- VERIFICAÇÃO REFORÇADA DA IMAGEM ---
                # Aguarda até 45 segundos pela confirmação visual
                sucesso_detectado = aguardar_imagem_na_tela("notas_dobradas.png", timeout=45)

                if sucesso_detectado:
                    # Fluxo normal: tudo correu bem, confirma as janelas
                    pyautogui.press("enter")
                    time.sleep(2.5)

                    pyautogui.press("enter")
                    time.sleep(2.5)

                    pyautogui.press("enter")
                    time.sleep(1)
                else:
                    # Tratamento de Erro: A imagem NÃO apareceu no tempo limite
                    print(f"   [ALERTA DE ERRO] A tela 'notas_dobradas.png' não apareceu para a loja {loja_limpa_para_rms} / Agenda {agenda}!")
                    
                    # Tenta apertar ESC para destravar a tela atual e poder ir para a próxima sem estragar o resto da fila
                    pyautogui.press("esc")
                    time.sleep(1.5)
                    pyautogui.press("esc")
                    time.sleep(1)
                    
                    print("   [AÇÃO] Pressionado ESC para ignorar travamento. Prosseguindo para a próxima tarefa...")

    print("\n[FIM] Automação finalizada com sucesso!")


if __name__ == "__main__":
    automatizar_rms()