import pyautogui
import time
import os

pyautogui.FAILSAFE = True

# --- CONFIGURAÇÕES DE COORDENADAS ---
CAMPO_CHAVE_ACESSO = (517, 385)
CLICA_CAPCHAT = (458, 440)  
BOTAO_CONTINUAR = (541, 507)     
BOTAO_DOWNLOAD = (548, 370) 
VOLTAR = (313,374)     
URL_SITE = "https://www.nfe.fazenda.gov.br/portal/consultaRecaptcha.aspx?tipoConsulta=resumo&tipoConteudo=7PhJ%20gAVw2g="

# --- LEITURA DO ARQUIVO NA ÁREA DE TRABALHO ---
caminho_desktop = os.path.join(os.path.expanduser("~"), "Desktop", "xml.txt")

try:
    with open(caminho_desktop, "r", encoding="utf-8") as arquivo:
        lista_de_notas = [linha.strip() for linha in arquivo if linha.strip()]
    print(f"Sucesso: {len(lista_de_notas)} notas carregadas do arquivo xml.txt.")
except FileNotFoundError:
    print(f"Erro: O arquivo não foi encontrado em: {caminho_desktop}")
    print("Verifique se o nome é exatamente 'xml.txt' e se está na Área de Trabalho.")
    exit()

print("Iniciando a automação em 3 segundos...")
time.sleep(3)

# Criamos uma cópia das notas que precisamos processar
notas_restantes = lista_de_notas.copy()

for i, chave_nota in enumerate(lista_de_notas):
    print(f"\n--- Processando nota {i+1} de {len(lista_de_notas)} ---")
    
    # 2. Digita a chave
    pyautogui.click(CAMPO_CHAVE_ACESSO)
    time.sleep(0.5)
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('backspace')
    pyautogui.write(chave_nota)
    time.sleep(1)
    
    pyautogui.click(CLICA_CAPCHAT)
    # 3. Pausa para o CAPTCHA
    #pyautogui.confirm(text='Resolva o CAPTCHA no navegador', title='Atenção', buttons=['OK'])
    time.sleep(2)
    
    # 4. Avança
    pyautogui.click(BOTAO_CONTINUAR)
    time.sleep(1)
    
    # 5. Download
    pyautogui.click(BOTAO_DOWNLOAD)
    time.sleep(1) 
    pyautogui.click(x=763, y=217)
    time.sleep(1)

    pyautogui.click(VOLTAR)
    time.sleep(1) 

    # --- REMOÇÃO DA NOTA DO ARQUIVO ---
    # Remove a nota atual da lista de pendentes
    notas_restantes.remove(chave_nota)
    
    # Sobreescreve o arquivo apenas com as notas que ainda faltam
    with open(caminho_desktop, "w", encoding="utf-8") as arquivo:
        for nota in notas_restantes:
            arquivo.write(nota + "\n")
            
    print(f"Nota {chave_nota} processada e removida do xml.txt.")

print("\nAutomação concluída!")