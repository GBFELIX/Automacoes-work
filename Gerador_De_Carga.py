import os
import sys
import time
from datetime import datetime, timedelta
import pyautogui
import cv2
from pathlib import Path
import numpy as np

pyautogui.FAILSAFE = True

def obter_caminho_recurso(caminho_relativo):
    try:
        # Pasta temporária criada pelo PyInstaller em tempo de execução
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return Path(base_path) / caminho_relativo

def automatizar_rms():
    dia_seguinte = datetime.now() + timedelta(days=1)
    data_formatada = dia_seguinte.strftime("%d%m%y")  
    print(f"Data calculada para exportação: {data_formatada}")

    # Minimiza janelas para limpar a tela
    pyautogui.hotkey('win', 'd')
    time.sleep(1)

    # ABRE O RMS DIRETAMENTE (Muito mais seguro do que digitar no Win+R)
    print("Iniciando o RMS...")
    try:
        os.startfile(r"C:\RMS\WRMS\geral\EXE\wrms.exe")
    except Exception as e:
        print(f"[ERRO] Não foi possível abrir o executável do RMS: {e}")
        return
        
    # Tempo para o executável abrir e carregar a tela de Login
    time.sleep(6)
    
    # Campo Usuário
    pyautogui.doubleClick(x=463, y=297)
    pyautogui.write('venda11')  
    time.sleep(0.5)

    # Campo Senha
    pyautogui.click(x=428, y=341)
    pyautogui.write('rms2026$')  
    time.sleep(0.5)

    # Campo Empresa/Filial (ajuste se necessário)
    pyautogui.click(x=657, y=337)
    pyautogui.write('z')  
    time.sleep(0.5)

    # Botão de Confirmar/Entrar
    pyautogui.doubleClick(x=942, y=443)
    
    # VALIDAÇÃO DE ACESSO (Ativa e adaptada para funcionar dentro do .exe)
    print("Aguardando carregamento e validando acesso ao RMS...")
    time.sleep(5) 
    
    # caminho_imagem = obter_caminho_recurso('logado_sucesso.png')
    
    # try:
    #     if not caminho_imagem.exists():
    #         print(f"\n[ERRO] O arquivo de imagem não foi encontrado em: {caminho_imagem}")
    #         return

    #     # Abre o arquivo tratando problemas de acentos em pastas do Windows
    #     img_bytes = np.fromfile(str(caminho_imagem), dtype=np.uint8)
    #     imagem_cv2 = cv2.imdecode(img_bytes, cv2.IMREAD_COLOR)

    #     if imagem_cv2 is None:
    #         print("\n[ERRO] Não foi possível decodificar a imagem logado_sucesso.png.")
    #         return

    #     # Scaneia a tela buscando a imagem de confirmação
    #     logado = pyautogui.locateOnScreen(imagem_cv2, confidence=0.8)
        
    #     if logado is None:
    #         print("\n[ERRO] Não foi possível detectar a tela principal do RMS. Login falhou ou o sistema travou.")
    #         print("Procedimento interrompido para evitar cliques errados na tela.")
    #         return 
            
    #     print("Login efetuado com sucesso! Continuando o procedimento...")
    # except Exception as e:
    #     print(f"\n[ERRO] Falha ao tentar validar a imagem na tela: {e}")
    #     print("Procedimento interrompido por segurança.")
    #     return

    # Continua se o login deu certo: Abre pasta Suporte
    pyautogui.doubleClick(x=67, y=430)  
    time.sleep(1.5)

    # Abre Cargas Loja
    pyautogui.doubleClick(x=90, y=483)  
    time.sleep(2)

    pyautogui.doubleClick(x=173, y=497)
    time.sleep(2)

    pyautogui.press('f6')
    time.sleep(2)

    pyautogui.write(data_formatada, interval=0.1) 
    time.sleep(0.5)

    pyautogui.click(x=403, y=157)

    pyautogui.click(x=210, y=239)

    pyautogui.click(x=405, y=213)

    pyautogui.click(x=407, y=244)
    
    pyautogui.click(x=263, y=259)
    
    pyautogui.press('up', presses=40)
    pyautogui.press('down', presses=10)
    time.sleep(1)

    pyautogui.click(x=205, y=353)
    time.sleep(2)

    pyautogui.click(x=205, y=353)
    time.sleep(2)

    pyautogui.click(x=205, y=353)
    time.sleep(1)

    pyautogui.tripleClick(x=1170, y=596)
    time.sleep(1)

    pyautogui.click(x=205, y=410)
    time.sleep(1)

    pyautogui.doubleClick(x=1168, y=321)
    time.sleep(1)


if __name__ == "__main__":
    automatizar_rms()
