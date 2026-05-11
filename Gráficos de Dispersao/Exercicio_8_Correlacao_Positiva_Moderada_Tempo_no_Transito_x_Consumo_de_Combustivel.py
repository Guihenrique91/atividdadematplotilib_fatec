#O tempo que um carro passa no trânsito impacta o consumo de combustível. Os dados de
#tempo no trânsito e o consumo foram coletados:

import matplotlib.pyplot as plt
import numpy as np

#Eixo X
tempo_transito = np.array([30, 45, 60, 20, 50, 40, 70, 55, 35, 25])

#Eixo Y
consumo_combustivel = np.array([5, 7, 8, 3, 7, 6, 9, 8, 6, 4])

a, b = np.polyfit(tempo_transito, consumo_combustivel, 1)

#Criando o grafico de disperção
plt.style.use('dark_background')
plt.figure(figsize=(10, 6))
plt.scatter( tempo_transito, consumo_combustivel, c=consumo_combustivel, cmap='plasma' , alpha=1, edgecolors='white', marker='o', s=100)

plt.plot(tempo_transito, a*tempo_transito + b, color="#FFD700", alpha = 1, linewidth=2,
         label=f'Tendência: y={a:.2f}x+{b:.2f}')

#Adicionando rotulos e titulos
plt.title('Relação Tempo no transito e consumo de combustivel')
plt.xlabel('Tempo no transito')
plt.ylabel('Consumo Combustivel')

#Exibindo o grafico
cbar = plt.colorbar()
cbar.set_label('Consumo Combustível', color='white')
plt.grid(True, linestyle= '--', alpha=0.5)

plt.legend()
plt.tight_layout()
plt.show()