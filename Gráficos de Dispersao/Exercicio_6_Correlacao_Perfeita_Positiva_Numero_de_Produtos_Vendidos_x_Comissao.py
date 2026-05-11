#Uma empresa paga comissão de forma proporcional ao número de produtos vendidos pelos
#seus vendedores. Os dados coletados são:
import matplotlib.pyplot as plt
import numpy as np

#Eixo X
produtos_vendidos = np.array([10, 15, 8, 12, 20, 25, 5, 18, 22, 30])

#Eixo Y
comissao = np.array([100, 150, 80, 120, 200, 250, 50, 180, 220, 300])

a, b = np.polyfit(produtos_vendidos, comissao, 1)

#Criando o grafico de disperção
plt.style.use('fivethirtyeight')
plt.figure(figsize=(11, 6))

plt.scatter( produtos_vendidos, comissao, c=produtos_vendidos, cmap='viridis' , alpha=1, edgecolors='k', marker='*', s=100)

plt.plot(produtos_vendidos, a*produtos_vendidos + b, color="#0B0548", alpha = 0.5, linewidth=2,
         label=f'Tendência: y={a:.2f}x+{b:.2f}')

#Adicionando rotulos e titulos
plt.xlabel('Produtos Vendidos')
plt.ylabel('Comissão Recebida')
plt.title('Número de Produtos Vendidos x Comissão Recebida')

#Exibindo o grafico
plt.colorbar( label= 'Produtos Vendidos')
plt.grid(True, linestyle= '--', alpha=0.5)

plt.legend()
plt.tight_layout()
plt.show()