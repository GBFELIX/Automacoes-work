import os
import shutil
from datetime import datetime
import time

# --- CONFIGURAÇÕES DE DIRETÓRIOS ---
# Base do caminho para as vendas (será completado pelo loop de 1 a 14)

CAMINHO_BASE_VENDA = r'X:\VENDA' 
CAMINHO_DESTINO_TAREFA1 = r'V:\CARGAS LOJAS VB\Promoções'
CAMINHO_DESTINO2_TAREFA1 = r'N:\\'
CAMINHO_DESTINO3_TAREFA1 = r'V:\CARGAS LOJAS VB\Promoções\BKP'

CAMINHO_ORIGEM_TAREFA2 = r'W:\\'
CAMINHO_DESTINO_ATUAL = r'V:\CARGAS LOJAS VB\CARGA_DIA_ATUAL'
CAMINHO_DESTINO_ANTERIOR = r'V:\CARGAS LOJAS VB\CARGA_DIA_ANTERIOR'

# CAMINHO_BASE_VENDA = r'C:\Users\gfsantana\Desktop\VENDA'
# CAMINHO_DESTINO_TAREFA1 = r'C:\Users\gfsantana\Desktop\cmp 2'
# CAMINHO_DESTINO2_TAREFA1 = r'C:\Users\gfsantana\Desktop\servidor cmp'

# CAMINHO_ORIGEM_TAREFA2 = r'C:\Users\gfsantana\Desktop\dbw'
# CAMINHO_DESTINO_ATUAL = r'C:\Users\gfsantana\Desktop\atua'
# CAMINHO_DESTINO_ANTERIOR = r'C:\Users\gfsantana\Desktop\ant'

EXTENSOES_ALVO = ['.bal', '.cmp', '.ex1', '.fra', '.nut', '.txi']

def limpar_pasta(pasta):
    """Apaga todos os arquivos de uma pasta sem deletar a pasta em si"""
    if not os.path.exists(pasta): return
    for arquivo in os.listdir(pasta):
        caminho_arquivo = os.path.join(pasta, arquivo)
        try:
            if os.path.isfile(caminho_arquivo) or os.path.islink(caminho_arquivo):
                os.unlink(caminho_arquivo) 
            elif os.path.isdir(caminho_arquivo):
                shutil.rmtree(caminho_arquivo) 
        except Exception as e:
            print(f"Erro ao apagar {caminho_arquivo}: {e}")

def rodar_tarefa_1():
    hoje = datetime.now()
    nome_exato_cmp = f"CMP{hoje.strftime('%d%m')}.txt"
    # Cria o nome temporário para o envio (ex: CMP2205.tmp)
    nome_temporario_cmp = f"CMP{hoje.strftime('%d%m')}.tmp" 
    encontrou = False
    
    print(f"\n--- Iniciando Tarefa 1 (Busca Automática Venda 1-14) ---")
    
    # Percorre de 1 até 14
    for i in range(1, 15):
        pasta_venda = f"{CAMINHO_BASE_VENDA}{i}"
        caminho_origem = os.path.join(pasta_venda, nome_exato_cmp)
        
        print(f"Verificando: {pasta_venda}...", end='\r')
        
        if os.path.exists(caminho_origem):
            print(f"\nArquivo encontrado na {pasta_venda}!")
            encontrou = True
            
            caminho_local = os.path.join(CAMINHO_DESTINO_TAREFA1, nome_exato_cmp)
            
            # Ajuste nos caminhos do servidor:
            # 1. Caminho final onde o servidor espera o .txt
            caminho_servidor_final = os.path.join(CAMINHO_DESTINO2_TAREFA1, nome_exato_cmp)
            # 2. Caminho temporário usando a extensão .tmp para a cópia inicial
            caminho_servidor_tmp = os.path.join(CAMINHO_DESTINO3_TAREFA1, nome_temporario_cmp)
            
            # Preserva o original e copia para promoções localmente
            shutil.copy(caminho_origem, caminho_local)

            with open(caminho_local, 'r', encoding='latin-1') as f:
                conteudo = f.read()
            
            novo_conteudo = conteudo.replace('999999', '000999')
            
            with open(caminho_local, 'w', encoding='latin-1') as f:
                f.write(novo_conteudo)

            shutil.copy(caminho_local, caminho_servidor_tmp)
            time.sleep(0.5) 

            # Renomeia o arquivo dentro do servidor de .tmp de volta para .txt
            if os.path.exists(caminho_servidor_tmp):
                shutil.copy(caminho_servidor_tmp, caminho_servidor_final)
                print(f"Sucesso: {nome_exato_cmp} enviado como temporário e alterado de volta para .txt no servidor.")
            else:
                print(f"Erro: Falha ao encontrar o arquivo temporário no servidor para renomear.")
                
            #break
            
    if not encontrou:
        print(f"\nErro: O arquivo {nome_exato_cmp} não foi localizado em nenhuma das 14 pastas de venda.")

def rodar_tarefa_2():
    hoje = datetime.now()
    data_hoje = hoje.date()
    limite_horario = hoje.replace(hour=17, minute=30, second=0, microsecond=0)

    print(f"\n--- Iniciando Tarefa 2 (Somente Hoje após as 17:30) ---")
    
    print("Limpando pasta CARGA_DIA_ANTERIOR...")
    limpar_pasta(CAMINHO_DESTINO_ANTERIOR)
    
    print("Movendo arquivos da ATUAL para ANTERIOR...")
    if os.path.exists(CAMINHO_DESTINO_ATUAL):
        for arquivo in os.listdir(CAMINHO_DESTINO_ATUAL):
            shutil.move(os.path.join(CAMINHO_DESTINO_ATUAL, arquivo), 
                        os.path.join(CAMINHO_DESTINO_ANTERIOR, arquivo))
    
    print(f"Buscando arquivos na origem {CAMINHO_ORIGEM_TAREFA2}...")
    if os.path.exists(CAMINHO_ORIGEM_TAREFA2):
        for item in os.listdir(CAMINHO_ORIGEM_TAREFA2):
            nome_ext = os.path.splitext(item)[1].lower()
            if nome_ext in EXTENSOES_ALVO:
                caminho_full = os.path.join(CAMINHO_ORIGEM_TAREFA2, item)
                mtime_dt = datetime.fromtimestamp(os.path.getmtime(caminho_full))
                
                if mtime_dt.date() == data_hoje and mtime_dt >= limite_horario:
                    shutil.copy2(caminho_full, CAMINHO_DESTINO_ATUAL)
                    print(f"Copiado: {item} (Modificado às {mtime_dt.strftime('%H:%M')})")
    else:
        print("Erro: Origem W:\\ inacessível.")

def rodar_tarefa_4():
    hoje = datetime.now()
    data_hoje = hoje.date()

    print(f"\n--- Iniciando Tarefa 4 (Dia todo) ---")
    
    print("Limpando pasta CARGA_DIA_ANTERIOR...")
    limpar_pasta(CAMINHO_DESTINO_ANTERIOR)
    
    print("Movendo arquivos da ATUAL para ANTERIOR...")
    if os.path.exists(CAMINHO_DESTINO_ATUAL):
        for arquivo in os.listdir(CAMINHO_DESTINO_ATUAL):
            shutil.move(os.path.join(CAMINHO_DESTINO_ATUAL, arquivo), 
                        os.path.join(CAMINHO_DESTINO_ANTERIOR, arquivo))
    
    print(f"Buscando arquivos na origem {CAMINHO_ORIGEM_TAREFA2}...")
    if os.path.exists(CAMINHO_ORIGEM_TAREFA2):
        for item in os.listdir(CAMINHO_ORIGEM_TAREFA2):
            nome_ext = os.path.splitext(item)[1].lower()
            if nome_ext in EXTENSOES_ALVO:
                caminho_full = os.path.join(CAMINHO_ORIGEM_TAREFA2, item)
                mtime_dt = datetime.fromtimestamp(os.path.getmtime(caminho_full))
                
                if mtime_dt.date() == data_hoje:
                    shutil.copy2(caminho_full, CAMINHO_DESTINO_ATUAL)
                    print(f"Copiado: {item} (Modificado às {mtime_dt.strftime('%H:%M')})")
    else:
        print("Erro: Origem W:\\ inacessível.")

if __name__ == "__main__":
    print("=== SISTEMA DE AUTOMAÇÃO DE ARQUIVOS ===")
    print("1 - Rodar BUSCA CMP E JOGAR NO EMPORIUM (Busca Automática Venda 1-14)")
    print("2 - Rodar CARGA (Cargas de Hoje após 17:30)")
    print("3 - Rodar Tarefa 1 e 2")
    print("4 - Rodar Carga (Sem filtro de Hora) PARA FIM DE SEMANA")
    print("5 - Rodar Tarefa 1 e 4 PARA FIM DE SEMANA")
    
    opcao = input("\nEscolha uma opção (1, 2, 3, 4 ou 5): ")
    
    if opcao == "1":
        rodar_tarefa_1()
    elif opcao == "2":
        rodar_tarefa_2()
    elif opcao == "3":
        rodar_tarefa_1()
        rodar_tarefa_2()
    elif opcao == "4":
        rodar_tarefa_4()
    elif opcao == "5":
        rodar_tarefa_1()
        rodar_tarefa_4()
    else:
        print("Opção inválida.")
    
    input("\nProcesso concluído. Pressione Enter para fechar...")