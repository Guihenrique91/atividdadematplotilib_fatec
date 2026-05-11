#Crie um gráfico de linha com duas séries de dados para mostrar a variação dos preços das 
#ações ao longo do tempo.


import matplotlib.pyplot as plt

#Dados
dia = ['Dia 1', 'Dia 2','Dia 3','Dia 4','Dia 5','Dia 6','Dia 7','Dia 8','Dia 9','Dia 10']
acao_x = [100, 102, 101, 103, 105, 106, 108, 107, 109, 110]
acao_y = [95, 96, 97, 98, 99, 100, 101, 102, 103, 104]

#Estilo do grafico
plt.style.use('bmh')

#Plotando as linhas
plt.plot(dia, acao_x, marker='o', label='Ação X (R$)')
plt.plot(dia, acao_y, marker='o', label='Ação Y (R$)')

#Personalização do grafico
plt.title('  Evolução de Preços de Ações ', fontsize=14, fontweight='bold')
plt.xlabel('Dia', fontsize =12, color='darkorange')
plt.ylabel('Ações', fontsize =12, color='darkorange')
plt.xticks(fontsize=11)
plt.yticks(fontsize=11)

#Legenda melhorada
plt.legend(fontsize=12, frameon=True, framealpha=0.6, edgecolor='black')

#grade
plt.grid(True, linestyle='--', alpha=0.5)

#Exibir o grafico
plt.show()