#A empresa fez um levantamento do número de faltas dos funcionários e sua pontualidade
#no trabalho. Quanto mais faltas, menos pontualidade. Os dados são:

import matplotlib.pyplot as plt
import numpy as np

#Eixo X
faltas = np.array([0, 2, 1, 3, 4, 5, 6, 7, 8, 9])

#Eixo Y
pontualidade = np.array([100, 80, 90, 70, 60, 50, 40, 30, 20, 10])

a, b = np.polyfit(faltas, pontualidade, 1)

#Criando o grafico de disperção
plt.style.use('ggplot')
plt.figure(figsize=(11, 6))

plt.scatter( faltas, pontualidade, c=pontualidade, cmap='inferno' , alpha=1, edgecolors='k', marker='s', s=100)

plt.plot(faltas, a*faltas + b, color="#0B0548", alpha = 0.5, linewidth=2,
         label=f'Tendência: y={a:.2f}x+{b:.2f}')

#Adicionando rotulos e titulos
plt.title('Numero de faltas e pontualidade')
plt.xlabel('Faltas')
plt.ylabel('Pontualidade')

#Exibindo o grafico
plt.colorbar( label= 'Pontualidade em %')
plt.grid(True, linestyle= '--', alpha=0.5)

plt.legend()
plt.tight_layout()
plt.show()