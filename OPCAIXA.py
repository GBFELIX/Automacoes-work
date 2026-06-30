import os
import sys
import time
from datetime import datetime, timedelta
import pyautogui
import cv2
from pathlib import Path
import numpy as np
import pyperclip  # Lembre-se: pip install pyperclip

pyautogui.FAILSAFE = True

def automatizar_rms():
    # --- 1. LOCALIZA O ARQUIVO NO DESKTOP ---
    desktop_path = Path.home() / "Desktop"
    arquivo_path = desktop_path / "fazoc.txt"

    if not arquivo_path.exists():
        print(f"Erro: O arquivo fazoc.txt não foi encontrado em: {arquivo_path}")
        return

    with open(arquivo_path, "r", encoding="utf-8") as arquivo:
        linhas = arquivo.readlines()
        print("leu")
    usuarios = []
    i = 0
    while i < len(linhas):
        linha = lines[i].strip() if (lines := linhas) else ""
        linha = linha.strip()
        
        # Agora o Python procura ativamente pela linha que começa com "Nome:"
        if linha.startswith("Nome:"):
            try:
                # Extrai o nome limpando a palavra "Nome:" da frente
                nome = linha.replace("Nome:", "").strip()
                
                login_linha = list(linhas)[i+1].strip()
                senha_linha = linhas[i+2].strip()
                cpf_linha = lines[i+3].strip() if (lines := linhas) else ""
                cpf_linha = cpf_linha.strip()
                filial_linha = linhas[i+4].strip()
                print("separou")
                
                # Limpa os rótulos internos para isolar as variáveis
                login_atual = login_linha.replace("login:", "").strip()
                senha = senha_linha.replace("Senha:", "").strip()
                cpf = cpf_linha
                filial = filial_linha
                
                # Guarda o bloco estruturado na memória
                usuarios.append({
                    "nome": nome,
                    "login_atual": login_atual,
                    "senha": senha,
                    "cpf": cpf,
                    "filial": filial
                })
                
                i += 5
                continue
            except IndexError:
                break
        
        i += 1

    usuarios_atualizados = []
    print(f"Foram encontrados {len(usuarios)} usuários para processar.")

    # --- 3. LOOP PARA PROCESSAR CADA USUÁRIO ---
    for i, user in enumerate(usuarios):
        nome = user["nome"]
        login_atual = user["login_atual"]
        senha = user["senha"]
        cpf = user["cpf"]
        filial = user["filial"]

        print(f"\n[Processando {i+1}/{len(usuarios)}] Nome Coletado com Sucesso: '{nome}'")

        # Se o usuário já tiver um login guardado, pula ele e mantém o bloco estruturado
        if login_atual != "":
            print(f"Usuário {nome} já possui login ({login_atual}). Pulando...")
            bloco_mantido = [f"Nome: {nome}", f"login: {login_atual}", f"Senha: {senha}", f"{cpf}", f"{filial}"]
            usuarios_atualizados.append(bloco_mantido)
            continue

        # --- SEU PROCESSO DO PYAUTOGUI ---
        time.sleep(4) # Tempo para você clicar na janela do RMS antes de começar

        pyautogui.press('F6')
        time.sleep(1)

        pyautogui.write('R')  
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)

        pyautogui.write(nome) # Escreve o Nome da vez
        time.sleep(1)

        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)

        pyautogui.write('F')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)

        pyautogui.write(cpf) # Escreve o CPF da vez
        time.sleep(1)

        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)

        pyautogui.write('RJ')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.write('Rio de janeiro')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.write('Olaria')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.write('21021020')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.write('RUA CMT VERGUEIRO DA CRUZ 226')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)

        for _ in range(6):
            pyautogui.press('enter')

        pyautogui.write('1')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.write('OC')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)

        # --- CAPTURA DO LOGIN GERADO NA TELA ---
        pyautogui.doubleClick(x=264, y=579) 
        time.sleep(0.3)
        pyautogui.hotkey('ctrl', 'c')
        time.sleep(0.5)
        
        login_gerado = pyperclip.paste().strip()
        print(f"-> Login capturado para {nome}: {login_gerado}")

        # --- RECONSTITUIÇÃO DOS SEUS CLIQUES FINAIS ---
        pyautogui.click(x=405, y=369)
        time.sleep(1)
        pyautogui.click(x=277, y=544)
        time.sleep(1)
        pyautogui.write('226')
        time.sleep(1)

        pyautogui.press('F4')
        time.sleep(1)
        pyautogui.press('f3')
        time.sleep(1)

        pyautogui.click(x=916, y=428)
        time.sleep(1)
        pyautogui.click(x=669, y=347)
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)

        pyautogui.click(x=576, y=347)
        time.sleep(1)
        pyautogui.write(nome)
        time.sleep(1)

        pyautogui.click(x=548, y=507)
        time.sleep(1)
        pyautogui.write(filial) 
        time.sleep(1)

        pyautogui.press('F4')
        time.sleep(1)
        pyautogui.press('left') 
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)

        pyautogui.click(x=449, y=297)
        time.sleep(1)
        pyautogui.write('a')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.write('t')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.write('m')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)

        pyautogui.click(x=690, y=380)
        time.sleep(1)
        pyautogui.click(x=696, y=416)
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)

        pyautogui.write('c')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.write('200')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        
        pyautogui.write(filial) 
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.write('n')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)

        pyautogui.press('f4')
        time.sleep(1)
        pyautogui.press('right') 
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)

        pyautogui.press('F3')
        time.sleep(1)
        # --- FIM DO PROCESSO DO USUÁRIO ATUAL ---

        # Monta o bloco atualizado com a tag "Nome: " de volta para manter o padrão
        bloco_atualizado = [
            f"Nome: {nome}",
            f"login: {login_gerado}",
            f"Senha: {senha}",
            f"{cpf}",
            f"{filial}"
        ]
        usuarios_atualizados.append(bloco_atualizado)
        time.sleep(2) 

    # --- 4. SALVAMENTO COMPLETO NO ARQUIVO TEXTO ---
    with open(arquivo_path, "w", encoding="utf-8") as arquivo:
        for idx, user_data in enumerate(usuarios_atualizados):
            for linha_dado in user_data:
                arquivo.write(f"{linha_dado}\n")
            if idx < len(usuarios_atualizados) - 1:
                arquivo.write("\n")

    print("\n[PRONTO] Arquivo atualizado com sucesso e sincronizado!")


def nova_automacao_2():
    # --- 1. LOCALIZA E LÊ O ARQUIVO NO DESKTOP ---
    desktop_path = Path.home() / "Desktop"
    arquivo_path = desktop_path / "fazoc.txt"

    if not arquivo_path.exists():
        print(f"Erro: O arquivo fazoc.txt não foi encontrado em: {arquivo_path}")
        return

    with open(arquivo_path, "r", encoding="utf-8") as arquivo:
        linhas = arquivo.readlines()

    usuarios = []
    i = 0
    while i < len(linhas):
        linha = linhas[i].strip()
        
        if linha.startswith("Nome:"):
            try:
                nome = linha.replace("Nome:", "").strip()
                login_linha = linhas[i+1].strip()
                senha_linha = linhas[i+2].strip()
                cpf_linha = linhas[i+3].strip()
                filial_linha = linhas[i+4].strip()
                
                login_atual = login_linha.replace("login:", "").strip()
                senha = senha_linha.replace("Senha:", "").strip()
                
                # Para a automação 2, só nos interessam os usuários que JÁ TÊM login preenchido
                if login_atual != "":
                    usuarios.append({
                        "nome": nome,
                        "login": login_atual,
                        "senha": senha
                    })
                i += 5
                continue
            except IndexError:
                break
        i += 1

    print(f"\n--- Iniciando a Segunda Automação ({len(usuarios)} usuários encontrados com login) ---")
    
    if len(usuarios) == 0:
        print("Nenhum usuário com login preenchido para processar na Automação 2.")
        return

    # --- 2. LOOP DE EXECUÇÃO NA TELA ---
    # Dá 3 segundos para você focar na janela certa antes de começar o primeiro
    time.sleep(3) 

    for idx, user in enumerate(usuarios):
        nome = user["nome"]
        login = user["login"]
        senha = user["senha"]

        print(f"[{idx+1}/{len(usuarios)}] Rodando Automação 2 para: {nome} (Login: {login})")

        # ---clica no botao azul
        # pyautogui.click(x=38, y=308)
        # time.sleep(0.5)

        # codigo
        pyautogui.click(x=175, y=257)
        time.sleep(0.5)
        pyautogui.write('_oc')
        time.sleep(0.5)

        # id
        pyautogui.press('tab')
        time.sleep(0.5)
        pyautogui.write(login)  # Injeta o login coletado do txt
        time.sleep(0.5)
        
        # mat 1
        pyautogui.press('tab')
        time.sleep(0.5)
        pyautogui.write(senha)  # Injeta a senha coletada do txt
        time.sleep(0.5)

        # mat 2
        pyautogui.press('tab')
        time.sleep(0.5)
        pyautogui.write(senha)  # Injeta a senha novamente
        time.sleep(0.5)

        pyautogui.press('tab')
        pyautogui.write(senha)  # Injeta a senha novamente
        time.sleep(0.5)
        
        # nome
        pyautogui.press('tab')
        time.sleep(0.5)
        pyautogui.press('tab')
        time.sleep(1)
        pyautogui.write(nome)   # Injeta o nome limpo coletado do txt
        time.sleep(0.5)
        
        # comentario
        pyautogui.click(x=170, y=496)
        time.sleep(0.5)
        pyautogui.write('op caixa')
        time.sleep(0.5)
        
        pyautogui.press('tab')
        pyautogui.press('tab')
        time.sleep(0.5)
        pyautogui.write('o')
        pyautogui.write('o')
        time.sleep(0.5)
        
        pyautogui.press('tab')
        pyautogui.press('tab')
        pyautogui.press('tab')
        pyautogui.press('tab')
        time.sleep(0.5)
        pyautogui.write('t')
        
        # Uma pequena pausa de 2 segundos para o sistema respirar antes de ir para o próximo usuário
        time.sleep(2)

    print("\n[SUCESSO] Todos os usuários da lista foram processados na Automação 2!")

if __name__ == "__main__":
    print("=" * 45)
    print("        MENU DE AUTOMAÇÕES AUTOMÁTICAS")
    print("=" * 45)
    print("[1] - Rodar Automação RMS")
    print("[2] - Rodar Segunda Automação (emporium)")
    print("[0] - Sair do Programa")
    print("=" * 45)
    
    opcao = input("Escolha qual automação deseja rodar: ").strip()
    
    if opcao == "1":
        automatizar_rms()
    elif opcao == "2":
        nova_automacao_2()
    elif opcao == "0":
        print("\nSaindo... Até mais!")
        sys.exit()
    else:
        print("\nOpção Inválida! Execute o script novamente e digite 1, 2 ou 0.")