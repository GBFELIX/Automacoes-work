import os
import re
import shutil  # Adicionado para mover os arquivos intrusos

# --- CONFIGURAÇÃO DOS CAMINHOS ---
#PASTA_FEITAS = r"U:\CONFIG CORRETO 9KB\N\Feitas"  # Pasta com os XMLs baixados
PASTA_FEITAS = r"C:\Users\gfsantana\Desktop\feitaas" 
ARQUIVO_TUDO = r"C:\Users\gfsantana\Desktop\tudo.txt"  # Arquivo de texto com todas as chaves
PASTA_INTRUSOS = r"U:\CONFIG CORRETO 9KB\N\Intrusos"  # Pasta para onde os intrusos serão movidos

def extrair_chave(texto):
    match = re.search(r'\d{44}', texto)
    return match.group(0) if match else None

# 1. Lê os XMLs da pasta para saber o que já foi feito
# Modificado: agora guardamos um dicionário vinculando a chave ao nome real do arquivo
feitas_dict = {}
if os.path.exists(PASTA_FEITAS):
    for arquivo in os.listdir(PASTA_FEITAS):
        chave = extrair_chave(arquivo)
        if chave:
            feitas_dict[chave] = arquivo
else:
    print(f"Erro: Pasta não encontrada: {PASTA_FEITAS}")
    exit()

# Set com as chaves encontradas na pasta (para manter a lógica anterior)
feitas = set(feitas_dict.keys())

# 2. Lê todas as chaves do arquivo de texto "tudo"
todas_as_chaves = set()
if os.path.exists(ARQUIVO_TUDO):
    with open(ARQUIVO_TUDO, "r", encoding="utf-8") as f:
        for linha in f:
            chave = extrair_chave(linha)
            if chave:
                todas_as_chaves.add(chave)
else:
    print(f"Erro: Arquivo não encontrado: {ARQUIVO_TUDO}")
    exit()

# 3. NOVO MÓDULO: Identifica e remove os intrusos da pasta "Feitas"
intrusos = feitas - todas_as_chaves

if intrusos:
    # Cria a pasta de intrusos se ela não existir
    if not os.path.exists(PASTA_INTRUSOS):
        os.makedirs(PASTA_INTRUSOS)
        
    print(f"Detectados {len(intrusos)} arquivos intrusos. Movendo...")
    for chave_intrusa in intrusos:
        nome_arquivo = feitas_dict[chave_intrusa]
        caminho_origem = os.path.join(PASTA_FEITAS, nome_arquivo)
        caminho_destino = os.path.join(PASTA_INTRUSOS, nome_arquivo)
        
        try:
            shutil.move(caminho_origem, caminho_destino)
            # Remove do nosso conjunto local para que o relatório final fique correto
            feitas.remove(chave_intrusa)
        except Exception as e:
            print(f"Erro ao mover o arquivo {nome_arquivo}: {e}")
else:
    print("Nenhum arquivo intruso detectado.")

# 4. Filtra as chaves que faltam de verdade
faltam_de_verdade = [chave for chave in todas_as_chaves if chave not in feitas]

# 5. Salva o resultado no xml.txt para o robô rodar
caminho_desktop = r"U:\CONFIG CORRETO 9KB\N\xml.txt"

with open(caminho_desktop, "w", encoding="utf-8") as f:
    for chave in faltam_de_verdade:
        f.write(f"{chave}\n")

print("\n--- Comparação Concluída ---")
print(f"Notas intrusas removidas: {len(intrusos)}")
print(f"Notas válidas feitas (XMLs mantidos): {len(feitas)}")
print(f"Notas que ainda faltam processar: {len(faltam_de_verdade)}")
print(f"Arquivo '{caminho_desktop}' atualizado para o robô!")