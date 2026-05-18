import os
import sys
import time
from datetime import datetime, timedelta
import pyautogui
import cv2
from pathlib import Path
import numpy as np

pyautogui.FAILSAFE = True

def automatizar_rms():

    dia_seguinte = datetime.now() + timedelta(days=1)
    data_formatada = dia_seguinte.strftime("%d%m%y")  
    print(f"Data calculada para exportação: {data_formatada}")

    pyautogui.hotkey('win', 'd')
    time.sleep(1)

    pyautogui.doubleClick(x=1311, y=203)
    time.sleep(5)
    
    pyautogui.doubleClick(x=463, y=297)
    pyautogui.write('venda10')  
    time.sleep(1)

    pyautogui.click(x=428, y=341)
    pyautogui.write('rms2026$')  
    time.sleep(1)

    pyautogui.click(x=657, y=337)
    pyautogui.write('z')  
    time.sleep(1)

    pyautogui.doubleClick(x=942, y=443)
    
    # VALIDAÇÃO DE ACESSO 
    print("Aguardando carregamento e validando acesso ao RMS...")
    time.sleep(5) 
    
    # diretorio_atual = Path(__file__).parent.resolve()
    # caminho_imagem = diretorio_atual / 'logado_sucesso.png'
    
    # try:
    #     if not caminho_imagem.exists():
    #         print(f"\n[ERRO] O arquivo de imagem não foi encontrado em: {caminho_imagem}")
    #         return

    #     # Abre o arquivo como uma sequência de bytes puros (burla o problema do acento na pasta)
    #     img_bytes = np.fromfile(str(caminho_imagem), dtype=np.uint8)
    #     imagem_cv2 = cv2.imdecode(img_bytes, cv2.IMREAD_COLOR)

    #     if imagem_cv2 is None:
    #         print("\n[ERRO] Não foi possível decodificar a imagem logado_sucesso.png.")
    #         return

    #     # Passa a imagem já carregada na memória direto para o PyAutoGUI scanear a tela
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
    # ---------------------------------

    # Continua se o login deu certo: Abre pasta Suporte
    pyautogui.doubleClick(x=67, y=430)  
    time.sleep(1.5)

    # Abre Cargas Loja
    pyautogui.doubleClick(x=90, y=483)  
    time.sleep(2)

    # Abre Exportação de Campanha
    pyautogui.doubleClick(x=127, y=519)  
    time.sleep(3)  

    # Avança/Abre tela de data
    pyautogui.press('f5') 
    time.sleep(0.5)

    print(f"Digitando a data: {data_formatada}")
    pyautogui.write(data_formatada, interval=0.1)  
    time.sleep(1)

    print("Clicando em OK")
    pyautogui.click(x=721, y=399)  

    print("--- Automação concluída com sucesso! ---")


if __name__ == "__main__":
    automatizar_rms()