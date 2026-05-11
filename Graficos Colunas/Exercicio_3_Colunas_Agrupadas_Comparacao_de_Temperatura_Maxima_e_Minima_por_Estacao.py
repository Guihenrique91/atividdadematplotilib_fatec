#Os dados abaixo representam as temperaturas médias máximas e mínimas em cada estação do
#ano, em uma determinada cidade:
#________________________________________________________
# Estação Temperatura Máxima (°C) |Temperatura Mínima (°C)
#Verão                        35 |                     25
#Outono                       28 |                     18
#Inverno                      20 |                     10
#Primavera                    30 |                     20
#--------------------------------------------------------

import matplotlib.pyplot as plt
import numpy as np

#Definição dos dados
x = np.arange(2)

verao = [35, 25] 
outono = [28, 18] 
inverno = [20, 10]
primavera = [30, 20]

width = 0.2 # Largura das Barras
plt.figure(figsize=(10, 5))
plt.style.use('fivethirtyeight')


#Criando o grafico de barras agrupadas
plt.bar(x - 1.5*width, verao, width, color='#d62728', label='Verão')
plt.bar(x - 0.5*width, outono, width, color='#ff7f0e', label='Outono')
plt.bar(x + 0.5*width, inverno, width, color='#1f77b4', label='Inverno')
plt.bar(x + 1.5*width, primavera, width, color='#2ca02c', label='Primavera')

#Personalizando rotulos e titulo
plt.xticks(x, ['Máximas ', 'Mínimas'])
plt.title('Temperatura Máxima e Mínima por Estação' , fontsize=20, fontweight='bold', pad=20)
plt.xlabel("Estações", fontsize=16)
plt.ylabel("Temperaturas", fontsize=16)
plt.legend(title="Estações", bbox_to_anchor=(1.05, 1), loc='upper left')

#Exibir grafico
plt.tight_layout()
plt.show()