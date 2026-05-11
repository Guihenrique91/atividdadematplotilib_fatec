#Crie um gráfico de linha que mostre a comparação das taxas de crescimento de ambas as 
#economias ao longo do tempo.

import matplotlib.pyplot as plt

#Dados
ano = ['2019', '2020', '2021', '2022', '2023']
economia_A = [2.5, 1.8, 2.0, 2.2, 2.4]
economia_B = [3.0, 2.5, 2.8, 3.1, 3.2]

#Estilo do grafico
plt.style.use('bmh')

#Plotando as linhas
plt.plot(ano, economia_A, marker='o', label='Economia A (%)')
plt.plot(ano, economia_B, marker='o', label='Economia B (%)')

#Personalização do grafico
plt.title('  Comparação de Taxas de Crescimento Anual', fontsize=14, fontweight='bold')
plt.xlabel('Ano', fontsize =12, color='darkorange')
plt.ylabel('Economia', fontsize =12, color='darkorange')
plt.xticks(fontsize=11)
plt.yticks(fontsize=11)

#Legenda melhorada
plt.legend(fontsize=12, frameon=True, framealpha=0.6, edgecolor='black')

#grade
plt.grid(True, linestyle='--', alpha=0.5)

#Exibir o grafico
plt.show()