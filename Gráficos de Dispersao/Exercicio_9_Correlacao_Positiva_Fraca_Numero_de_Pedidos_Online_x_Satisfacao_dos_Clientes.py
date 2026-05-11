#Uma empresa quer analisar a relação entre o número de pedidos feitos por clientes online
#e seu nível de satisfação. Os dados coletados são:

import matplotlib.pyplot as plt
import numpy as np

#Eixo X
pedidos_online = np.array([5, 3, 8, 6, 10, 4, 7, 9, 2, 1])

#Eixo Y
nivel_satisfacao = np.array([9, 7, 10, 8, 10, 7, 9, 10, 6, 4])

a, b = np.polyfit(pedidos_online, nivel_satisfacao, 1)

#Criando o grafico de disperção
plt.style.use('seaborn-v0_8')
plt.figure(figsize=(11, 6))

plt.scatter( pedidos_online, nivel_satisfacao, c=nivel_satisfacao, cmap='YlGnBu' , alpha=1, edgecolors='k', marker='^', s=100)

plt.plot(pedidos_online, a*pedidos_online + b, color="#FFD700", alpha = 0.5, linewidth=2,
         label=f'Tendência: y={a:.2f}x+{b:.2f}')

#Adicionando rotulos e titulos
plt.xlabel('Pedidos Online')
plt.ylabel('Nivel de Sastifação ')
plt.title('Relação numero de pedidos online e satisfação dos clientes')

#Exibindo o grafico
plt.colorbar( label= 'Nivel de satisfação')
plt.grid(True, linestyle= '--', alpha=0.5)

plt.legend()
plt.tight_layout()
plt.show()