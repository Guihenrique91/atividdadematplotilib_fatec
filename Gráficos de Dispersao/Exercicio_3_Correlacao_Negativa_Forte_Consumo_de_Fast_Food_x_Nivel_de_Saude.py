#Pesquisadores analisaram a relação entre o consumo de fast food e o nível de saúde de
#um grupo de pessoas. Os dados coletados são:

import matplotlib.pyplot as plt
import numpy as np

#Eixo X
fast_food = np.array([10, 8, 12, 15, 5, 3, 1, 6, 9, 7])

#Eixo Y
nivel_saude = np.array([40, 50, 30, 25, 65, 80, 90, 55, 45, 50])

a, b = np.polyfit(fast_food, nivel_saude, 1)

#Criando o grafico de disperção
plt.style.use('fivethirtyeight')
plt.figure(figsize=(11, 6))

plt.scatter( fast_food, nivel_saude, c=nivel_saude, cmap='RdYlGn' , alpha=1, edgecolors='k', marker='s', s=100)

plt.plot(fast_food, a*fast_food + b, color='red', alpha = 0.5, linewidth=2,
         label=f'Tendência: y={a:.2f}x+{b:.2f}')

#Adicionando rotulos e titulos
plt.xlabel('Fast Food por semana')
plt.ylabel('Nivel de Saude')
plt.title('Consumo de Fast Food x Nível de Saúde')

#Exibindo o grafico
plt.colorbar( label= 'Nivel de Saude')
plt.grid(True, linestyle= '--', alpha=0.5)

plt.legend()
plt.tight_layout()
plt.show()