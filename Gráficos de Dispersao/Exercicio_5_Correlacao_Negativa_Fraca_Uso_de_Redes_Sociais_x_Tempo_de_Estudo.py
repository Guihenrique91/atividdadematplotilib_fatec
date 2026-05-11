#Quer-se analisar o efeito do uso de redes sociais sobre o tempo que os estudantes dedicam
#ao estudo. Os dados são:

import matplotlib.pyplot as plt
import numpy as np

#Eixo X
horas_redes_sociais = np.array([10, 12, 8, 6, 15, 4, 7, 9, 14, 5])

#Eixo Y
horas_estudo_semana = np.array([5, 4, 6, 7, 3, 8, 6, 5, 4, 7])

a, b = np.polyfit(horas_redes_sociais, horas_estudo_semana, 1)

#Criando o grafico de disperção
plt.style.use('fivethirtyeight')
plt.figure(figsize=(11, 6))

plt.scatter( horas_redes_sociais, horas_estudo_semana, c=horas_estudo_semana, cmap='viridis' , alpha=1, edgecolors='k', marker='*', s=100)

plt.plot(horas_redes_sociais, a*horas_redes_sociais + b, color="#0B0548", alpha = 0.5, linewidth=2,
         label=f'Tendência: y={a:.2f}x+{b:.2f}')

#Adicionando rotulos e titulos
plt.xlabel('Horas em Redes Sociais por Semana')
plt.ylabel('Horas de Estudo por Semana')
plt.title('Uso de Redes Sociais x Tempo de Estudo')

#Exibindo o grafico
plt.colorbar( label= 'Horas de Estudo')
plt.grid(True, linestyle= '--', alpha=0.5)

plt.legend()
plt.tight_layout()
plt.show()