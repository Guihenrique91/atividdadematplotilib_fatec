#Crie um gráfico de linha que mostre as vendas de ambos os produtos ao longo dos meses. 
import matplotlib.pyplot as plt

#Dados
mes = ['Janeiro', 'Feveiro', 'Marco', 'Abril', 'Maio', 'Junho']
produto_x = [200, 210, 180, 220, 230, 240]
produto_y = [150, 170, 160, 190, 200, 210]

#Estilo do grafico
plt.style.use('bmh')

#Plotando as linhas
plt.plot(mes, produto_x, marker='o', label='Produto X')
plt.plot(mes, produto_y, marker='o', label='Produto Y')

#Personalização do grafico
plt.title(' Evolução das Vendas', fontsize=14, fontweight='bold')
plt.xlabel('Meses', fontsize =12, color='darkorange')
plt.ylabel('Produtos em Unidades', fontsize =12, color='darkorange')
plt.xticks(fontsize=11)
plt.yticks(fontsize=11)

#Legenda melhorada
plt.legend(fontsize=12, frameon=True, framealpha=0.6, edgecolor='black')

#grade
plt.grid(True, linestyle='--', alpha=0.5)

#Exibir o grafico
plt.show()