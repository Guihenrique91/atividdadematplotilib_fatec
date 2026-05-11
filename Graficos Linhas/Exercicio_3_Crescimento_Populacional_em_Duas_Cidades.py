#Crie um gráfico de linha que mostre a variação populacional de ambas as cidades ao longo 
#do tempo. Use uma linha diferente para cada cidade e adicione uma legenda.

import matplotlib.pyplot as plt

#Dados
anos = ['2020', '2021', '2022', '2023', '2024']
cidade_A = [500, 520, 540, 560, 580]
cidade_B = [450, 460, 470, 490, 510]

#Estilo do grafico
plt.style.use('bmh')

#Plotando as linhas
plt.plot(anos, cidade_A, marker='o', label='Cidade A')
plt.plot(anos, cidade_B, marker='o', label='Cidade B')

#Personalização do grafico
plt.title('Crescimento Populacional', fontsize=14, fontweight='bold')
plt.xlabel('Anos', fontsize =12, color='darkorange')
plt.ylabel('Cidades', fontsize =12, color='darkorange')
plt.xticks(fontsize=11)
plt.yticks(fontsize=11)

#Legenda melhorada
plt.legend(fontsize=12, frameon=True, framealpha=0.6, edgecolor='black')

#grade
plt.grid(True, linestyle='--', alpha=0.5)

#Exibir o grafico
plt.show()