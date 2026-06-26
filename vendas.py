import pandas as pd

df = pd.read_excel('Vendas_empresas.xlsx')





""" pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
 """
quantitativas = df[[]]
quantitativas = df[["ID_Funcionario", "Idade", "Salario", "Vendas_Mes", "Horas_Extras"]]
""" print(quantitativas) """

Sumo_vendas_Meta_Alcancada = df[df["Meta_Alcancada"] == "Sim" ]["Nome"]
print(Sumo_vendas_Meta_Alcancada)

""" #Para controle com uma serie/coluna
Sumo_vendas_Meta_Alcancada = df[df["Meta_Alcancada"] == "Sim"]["Vendas_Mes"].sum()
#Para controle com 2 ou mais colunas
Sumo_vendas_Meta_Alcancada = df[(df["Meta_Alcancada"] == "Sim") & (df["Salario"] > 5000)]["Vendas_Mes"].sum() """