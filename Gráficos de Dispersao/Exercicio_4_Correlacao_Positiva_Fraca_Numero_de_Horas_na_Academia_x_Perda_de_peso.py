#Um grupo de pessoas começou a frequentar a academia, e os dados de horas de treino e
#perda de peso foram coletados:

import matplotlib.pyplot as plt
import numpy as np

#Eixo X
horas_academia_semana = np.array([4, 5, 6, 3, 7, 2, 8, 1, 9, 10])

#Eixo Y
perda_de_peso = np.array([1.5, 2.0, 2.3, 1.0, 3.0, 0.5, 3.5, 0.2, 4.0, 4.5])

a, b = np.polyfit(horas_academia_semana, perda_de_peso, 1)

#Criando o grafico de disperção
plt.style.use('fivethirtyeight')
plt.figure(figsize=(11, 6))
plt.scatter( horas_academia_semana, perda_de_peso, c=perda_de_peso, cmap='magma' , alpha=1, edgecolors='k', marker='o', s=100)

plt.plot(horas_academia_semana, a*horas_academia_semana + b, color="#0B0548", alpha = 0.5, linewidth=2,
         label=f'Tendência: y={a:.2f}x+{b:.2f}')

#Adicionando rotulos e titulos
plt.xlabel('Horas na academia por semana')
plt.ylabel('Perda de Peso')
plt.title('Consumo de Fast Food x Nível de Saúde')

#Exibindo o grafico
plt.colorbar( label= 'Perda de peso')
plt.grid(True, linestyle= '--', alpha=0.5)

plt.legend()
plt.tight_layout()
plt.show()