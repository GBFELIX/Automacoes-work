import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 1. Configuração do Driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# URL da página de login 
url_login = "https://zsintranet.zonasul.com.br/Acesso/ManterUsuario.aspx"
driver.get(url_login)

# Caminho do arquivo
caminho_txt = r"C:\Users\gfsantana\Desktop\Demitidos.txt"

def fazer_login():
    try:
        print("Realizando login...")
       
        driver.find_element(By.ID, "ctl00_ContentPlaceHolder1_txtUserName").send_keys("gfsantana")
        driver.find_element(By.ID, "ctl00_ContentPlaceHolder1_txtPassword").send_keys("Zs0207@@")
        driver.find_element(By.ID, "ctl00_ContentPlaceHolder1_btnLogar").click()
        
        time.sleep(2)

        driver.find_element(By.ID, "collapseMenuTitle").click()

        driver.find_element(By.ID, "inputBuscaMenuCollapse").send_keys("usuário")

        time.sleep(1)

        elemento_menu = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//a[@data-iditem='63']"))
        )
        driver.execute_script("arguments[0].click();", elemento_menu)
        print("Menu acessado com sucesso!")

        
    except Exception as e:
        print(f"Erro no login: {e}")
        input("Por favor, faça o login manualmente e pressione Enter aqui...")

def automacao_demitidos():
    try:
        # Chama a função de login antes de começar a lista
        fazer_login()

        with open(caminho_txt, "r", encoding="utf-8") as f:
            nomes = [linha.strip() for linha in f if linha.strip()]

        for nome in nomes:
            print(f"Iniciando processo para: {nome}")

            # 2. Clica na lupa
            driver.find_element(By.ID, "ctl00_ctl00_ctl00_ContentPlaceHolder1_ContentPlaceHolder1_ContentPlaceHolder1_btnPesquisarColaborador").click()
            time.sleep(1)

            # 3. Coloca o nome no campo
            campo_nome = driver.find_element(By.ID, "ctl00_ctl00_ctl00_ContentPlaceHolder1_ContentPlaceHolder1_ContentPlaceHolder1_ctlPesquisaColaborador_txtNome")
            campo_nome.clear()
            campo_nome.send_keys(nome)

            # 4. Pesquisa (Clica no botão de buscar)
            driver.find_element(By.ID, "ctl00_ctl00_ctl00_ContentPlaceHolder1_ContentPlaceHolder1_ContentPlaceHolder1_ctlPesquisaColaborador_btnPesquisar").click()
            time.sleep(2)

            # 5. Clica no confirma ao lado do nome
            driver.find_element(By.ID, "ctl00_ctl00_ctl00_ContentPlaceHolder1_ContentPlaceHolder1_ContentPlaceHolder1_ctlPesquisaColaborador_grvColaborador_ctl02_btnSelecionaUsuario").click()
            time.sleep(2)

            # 6. Marca todos como Não
            driver.find_element(By.ID, "ctl00_ctl00_ctl00_ContentPlaceHolder1_ContentPlaceHolder1_ContentPlaceHolder1_rbtIndExtranet_0").click()
            driver.find_element(By.ID, "ctl00_ctl00_ctl00_ContentPlaceHolder1_ContentPlaceHolder1_ContentPlaceHolder1_rbtIndAutenticaAD_0").click()
            driver.find_element(By.ID, "ctl00_ctl00_ctl00_ContentPlaceHolder1_ContentPlaceHolder1_ContentPlaceHolder1_rblAtivo_0").click()
            driver.find_element(By.ID, "ctl00_ctl00_ctl00_ContentPlaceHolder1_ContentPlaceHolder1_ContentPlaceHolder1_rbtHomologacao_0").click()
            driver.find_element(By.ID, "ctl00_ctl00_ctl00_ContentPlaceHolder1_ContentPlaceHolder1_ContentPlaceHolder1_rblAtivoAD_0").click()

            # 7. Clica em Alterar
            driver.find_element(By.ID, "ctl00_ctl00_ctl00_ContentPlaceHolder1_ContentPlaceHolder1_ContentPlaceHolder1_btnAlterar").click()
            time.sleep(2) 

            print(f"Finalizado: {nome}")

    except Exception as e:
        print(f"Ocorreu um erro: {e}")
    finally:
        print("Processamento da lista concluído.")
        driver.quit() # Remova o comentário se quiser que o Chrome feche sozinho no fim

if __name__ == "__main__":
    automacao_demitidos()