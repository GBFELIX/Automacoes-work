import os
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
import ctypes  # Nativo do Python, usado para pausar com a janela de aviso
import pyautogui

# Ativa o FailSafe (Arraste o mouse para o canto superior esquerdo para parar o script)
pyautogui.FAILSAFE = True

# --- DICIONÁRIO COMPLETO COM OS DÍGITOS DAS LOJAS E PIZZARIAS ---
MAPA_LOJAS_COMPLETO = {
    # Lojas Padrão e Especiais
    "1": "1-9", "3": "3-5", "4": "4-3", "5": "5-1", "6": "6-0", "7": "7-8", "8": "8-6", "9": "9-4", "10": "10-8",
    "11": "11-6", "12": "12-4", "13": "13-2", "14": "14-0", "15": "15-9", "17": "17-5", "18": "18-3", "19": "19-1",
    "20": "20-5", "21": "21-3", "22": "22-1", "23": "23-0", "25": "25-6", "26": "26-4", "27": "27-2", "28": "28-0",
    "29": "29-9", "30": "30-2", "31": "31-0", "32": "32-9", "33": "33-7", "34": "34-5", "35": "35-3", "36": "36-1",
    "37": "37-0", "38": "38-8", "39": "39-6", "40": "40-0", "41": "41-8", "42": "42-6", "43": "43-4", "44": "44-2",
    "45": "45-0", "46": "46-9", "48": "48-5", "700": "700-5", "702": "702-1", "1129": "1129-0",
    
    # Pizzarias
    "1008": "1008-1", "1010": "1010-3", "1012": "1012-0", "1013": "1013-8", "1014": "1014-6", "1016": "1016-2",
    "1017": "1017-0", "1020": "1020-0", "1022": "1022-7", "1023": "1023-5", "1032": "1032-4", "1034": "1034-0",
    "1035": "1035-8", "1038": "1038-3", "1040": "1040-5", "1041": "1041-3", "1043": "1043-0", "1044": "1044-8",
    "1045": "1045-6", "1046": "1046-4", "1047": "1047-2", "1048": "1048-0", "1700": "1700-0", "1702": "1702-7"
}

def exibir_aviso_loja(codigo_loja):
    """Cria uma janela pop-up do Windows que pausa o Python até o usuário clicar em OK"""
    mensagem = (
        f"O processo da loja {codigo_loja} foi enviado.\n\n"
        "Aguarde o sistema terminar. Quando o RMS estiver pronto para a próxima, clique em OK."
    )
    titulo = "Controle de Fluxo - Automação"
    resposta = ctypes.windll.user32.MessageBoxW(
        0, mensagem, titulo, 0x40000 | 0x1 | 0x40
    )
    return resposta  # 1 significa OK, 2 significa Cancelar


def selecionar_data():
    """Menu para capturar a data operacional desejada"""
    print("\n" + "=" * 50)
    print("               SELEÇÃO DE DATA")
    print("=" * 50)
    print("[1] - Usar a data de ONTEM")
    print("[2] - Usar a data de HOJE")
    print("[3] - Usar a data de AMANHÃ")
    print("=" * 50)
    
    escolha = input("Escolha a opção de data: ").strip()
    base_time = datetime.now()
    
    if escolha == "1":
        data_calculada = (base_time - timedelta(days=1)).strftime("%d%m%y")
        print(f"[OK] Data operacional: {data_calculada} (Ontem)")
        return data_calculada
    elif escolha == "3":
        data_calculada = (base_time + timedelta(days=1)).strftime("%d%m%y")
        print(f"[OK] Data operacional: {data_calculada} (Amanhã)")
        return data_calculada
    else:
        data_calculada = base_time.strftime("%d%m%y")
        print(f"[OK] Data operacional: {data_calculada} (Hoje)")
        return data_calculada


def filtrar_lojas_por_setor():
    """Filtra o escopo de lojas baseado no setor selecionado para o computador atual"""
    print("\n" + "=" * 50)
    print("          PARTIÇÃO DE SETORES / PC")
    print("=" * 50)
    print("[1] - Setor 1 (Lojas 1 a 10)")
    print("[2] - Setor 2 (Lojas 11 a 20)")
    print("[3] - Setor 3 (Lojas 21 a 30)")
    print("[4] - Setor 4 (Lojas 31 a 40)")
    print("[5] - Setor 5 (Lojas 41 a 48)")
    print("[6] - Modo Pizzarias (Todas as Pizzarias)")
    print("[7] - Ler arquivo 'loja.txt' completo do Desktop")
    print("=" * 50)
    
    opcao = input("Selecione o setor deste computador: ").strip()
    lojas_filtradas = []
    
    if opcao == "1":
        # Filtra chaves numéricas de 1 a 10
        lojas_filtradas = [v for k, v in MAPA_LOJAS_COMPLETO.items() if k.isdigit() and 1 <= int(k) <= 10]
    elif opcao == "2":
        lojas_filtradas = [v for k, v in MAPA_LOJAS_COMPLETO.items() if k.isdigit() and 11 <= int(k) <= 20]
    elif opcao == "3":
        lojas_filtradas = [v for k, v in MAPA_LOJAS_COMPLETO.items() if k.isdigit() and 21 <= int(k) <= 30]
    elif opcao == "4":
        lojas_filtradas = [v for k, v in MAPA_LOJAS_COMPLETO.items() if k.isdigit() and 31 <= int(k) <= 40]
    elif opcao == "5":
        lojas_filtradas = [v for k, v in MAPA_LOJAS_COMPLETO.items() if k.isdigit() and 41 <= int(k) <= 48]
    elif opcao == "6":
        # Pizzarias começam com 10 ou 17 e possuem comprimento igual ou superior a 4 caracteres
        lojas_filtradas = [v for k, v in MAPA_LOJAS_COMPLETO.items() if len(k) >= 4 and (k.startswith("10") or k.startswith("17"))]
    elif opcao == "7":
        desktop_path = Path.home() / "Desktop"
        arquivo_loja_path = desktop_path / "loja.txt"
        if not arquivo_loja_path.exists():
            print(f"[ERRO] O arquivo loja.txt não foi encontrado em: {arquivo_loja_path}")
            return None
        
        with open(arquivo_loja_path, "r", encoding="utf-8") as arquivo:
            linhas_txt = [linha.strip() for linha in arquivo.readlines() if linha.strip()]
        
        # Converte as entradas do TXT (com ou sem hífen) para o formato correto mapeado
        for item in linhas_txt:
            id_puro = item.split("-")[0].strip()
            if id_puro in MAPA_LOJAS_COMPLETO:
                lojas_filtradas.append(MAPA_LOJAS_COMPLETO[id_puro])
            else:
                print(f"[AVISO] Código {item} não localizado na tabela interna do script.")
    else:
        print("[ERRO] Opção inválida.")
        return None

    # Adiciona as exceções globais fora do range padrão (ex: 700, 702, 1129) caso o setor inclua lojas especiais via arquivo
    return lojas_filtradas


def automatizar_rms():
    # Coleta os filtros e partições antes de iniciar a interface gráfica
    lojas = filtrar_lojas_por_setor()
    if not lojas:
        print("[ENCERRADO] Nenhuma loja carregada.")
        return
        
    data_operacional = selecionar_data()
    
    print(f"\n[PRONTO] {len(lojas)} lojas mapeadas para processamento: {lojas}")
    input("Pressione ENTER no terminal para autorizar o início dos comandos de tela...")

    # --- 1. LEITURA DO ARQUIVO LOJA.TXT ---
    # Preservado conforme a estrutura original do seu arquivo, mantendo compatibilidade
    desktop_path = Path.home() / "Desktop"
    arquivo_loja_path = desktop_path / "loja.txt"

    print("Aguardando carregamento do sistema...")
    time.sleep(5)

    # Navegação inicial fixa até chegar na tela das lojas
    pyautogui.doubleClick(x=67, y=430)
    time.sleep(1.5)

    pyautogui.doubleClick(x=91, y=445)
    time.sleep(1)

    pyautogui.doubleClick(x=134, y=461)
    time.sleep(2)

    # --- 3. LOOP PROCESSANDO CADA LOJA FILTRADA ---
    for i, loja_com_hifen in enumerate(lojas):
        # Transforma o padrão "1-9" em "19", ou "702-1" em "7021" para o input do campo
        loja_limpa_para_rms = loja_com_hifen.replace("-", "")
        
        print(f"\n[{i+1}/{len(lojas)}] Processando Loja Atual: {loja_com_hifen} (Digitando: {loja_limpa_para_rms})")

        # Clica no campo de digitar a loja
        pyautogui.doubleClick(x=276, y=144)
        time.sleep(0.3)

        # TÁTICA BRUTA DE LIMPEZA: Força a exclusão de dados antigos para evitar sobreposição
        pyautogui.press('delete', presses=10, interval=0.02)
        pyautogui.press('backspace', presses=10, interval=0.02)
        time.sleep(0.3)

        # Injeta o código estruturado sem hífen
        pyautogui.write(loja_limpa_para_rms)
        time.sleep(0.5)

        # Clica no botão de pesquisa/confirmação
        pyautogui.click(x=251, y=186)
        time.sleep(3.5)

        # Escreve a data calculada (Ontem, Hoje ou Amanhã)
        pyautogui.write(data_operacional)
        time.sleep(1)

        # --- 4. CONTROLE DE TEMPO INCERTO ---
        # O script para aqui e abre a janela por cima de tudo.
        # Quando a loja terminar no RMS, você clica OK ou aperta ENTER.
        acao_usuario = exibir_aviso_loja(loja_com_hifen)

        # Se você clicar em "Cancelar" (Cancel), ele interrompe o script
        if acao_usuario == 2:
            print("\nAutomação interrompida pelo usuário.")
            break

    print("\n[FIM] O script processou todas as lojas com sucesso!")


if __name__ == "__main__":
    # Minimiza janelas para limpar a tela (Win + D)
    # pyautogui.hotkey("win", "d")
    # time.sleep(1)

    # # --- 2. ABERTURA DO RMS ---
    # print("Iniciando o RMS...")
    # try:
    #     os.startfile(r"C:\Users\gfsantana\Downloads\RMS.rdp")
    # except Exception as e:
    #     print(f"[ERRO] Não foi possível abrir o executável do RMS: {e}")
    #     sys.exit()

    # # Tempo para o executável abrir e carregar a tela de Login
    # time.sleep(6)

    # # Campo Usuário
    # pyautogui.doubleClick(x=463, y=297)
    # pyautogui.write("venda11")
    # time.sleep(0.5)

    # # Campo Senha
    # pyautogui.click(x=428, y=341)
    # pyautogui.write("rms2026$")
    # time.sleep(0.5)

    # # Campo Empresa/Filial
    # pyautogui.click(x=657, y=337)
    # pyautogui.write("z")
    # time.sleep(0.5)

    # # Botão de Confirmar/Entrar
    # pyautogui.doubleClick(x=942, y=443)
    
    automatizar_rms()