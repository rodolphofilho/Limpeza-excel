import pandas as pd
import os

Pasta_excel = 'Arquivo_Excel'

dfs = [] 

for arq in os.listdir(Pasta_excel):
    if arq.endswith('.xlsx'):
        caminho = os.path.join(Pasta_excel, arq)
        df = pd.read_excel(caminho)
        dfs.append(df) 

df_conectado = pd.concat(dfs, ignore_index=True) # Concatena os execel em um único execel

print(df_conectado) # Exibe o DataFrame resultante da concatenação

#coluna

colunas_selecionadas = [
    'Data da Inspeção',
    'Auditor',
    'Amostra',
    'Unidade Organizacional',
    'Selecione a atividade acompanhada',
    'Detalhe da atividade:',
    'Colaborador Próprio Inspecionado 01',
    'Colaborador Próprio Inspecionado 02',
    'Colaborador Próprio Inspecionado 03',
    'Colaborador Próprio Inspecionado 04',
    'Colaborador Próprio Inspecionado 05',
    'Colaborador Próprio Inspecionado 06',
   'Equipe Contratada Inspecionada'
]

df_selecionado = df_conectado[colunas_selecionadas]
print(df_selecionado)

PASTA_SAIDA = 'saida'

if not os.path.exists(PASTA_SAIDA):
    os.makedirs(PASTA_SAIDA)

caminho_saida = os.path.join(PASTA_SAIDA, 'extraida.xlsx')

df_selecionado.to_excel(caminho_saida, index=False) # Salvar o DataFrame em um arquivo Excel

print(f"Arquivo salvo em: {caminho_saida}")  



