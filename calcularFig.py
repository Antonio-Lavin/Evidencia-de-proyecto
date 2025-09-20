import pandas as pd
from figuras import *

df = pd.read_csv("figuras.csv")
print("El archivo ha sido leido")


for index, row in df.iterrows():
	print(f"Fila {index}: FIGURA={row['FIGURA']}, MEDIDA1={row['MEDIDA1']}, MEDIDA2={row['MEDIDA2']}")
	if (row['FIGURA'] == "c"):
		print (circulo(row['MEDIDA1']))
	if (row['FIGURA'] == "r"):
		print (rectangulo(row['MEDIDA1'], row['MEDIDA2']))
	if (row['FIGURA'] == "t"):
		if (row['MEDIDA1'] == row['MEDIDA2']):
			print (trianguloE(row['MEDIDA1']))
		else:
			print (trianguloR(row['MEDIDA1'], row['MEDIDA2']))

