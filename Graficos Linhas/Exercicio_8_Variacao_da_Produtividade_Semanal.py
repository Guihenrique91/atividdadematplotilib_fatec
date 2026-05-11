#Crie um gráfico de linha que mostre a produtividade ao longo dos dias para ambas as
#semanas.

import matplotlib.pyplot as plt

#Dados
dias_semana = ['Segunda-Feira', 'Terça-Feira', 'Quarta-Feira', 'Quinta-Feira', 'Sexta-Feira']
semana_1 = [120, 130, 125, 140, 135]
semana_2 = [110, 115, 120, 130, 125]

#Estilo do grafico
plt.style.use('bmh')

#Plotando as linhas
plt.plot(dias_semana, semana_1, marker='o', label='Semana 1 (unidades)')
plt.plot(dias_semana, semana_2, marker='o', label='Semana 2 (unidades)')

#Personalização do grafico
plt.title(' Variação da Produtividade Semanal ', fontsize=14, fontweight='bold')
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