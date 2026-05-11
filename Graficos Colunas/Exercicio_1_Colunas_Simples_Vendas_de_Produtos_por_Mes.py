#Uma loja de eletrônicos registrou suas vendas mensais de um produto específico ao longo de 6
#meses.

import matplotlib.pyplot as plt

# Dados
mes = ['Janeiro', 'Fevereiro', 'Março', 'Abril','Maio', 'Junho']
vendas = [120, 150, 130, 170, 160, 180]

#Criando o grafico de barrasw
plt.barh(mes, vendas, color=['purple', 'pink', 'red'], edgecolor='black', alpha=0.7)

#Adicionando titulos e rotulos
plt.xlabel("Mes")
plt.ylabel("Vendas")
plt.title("Vendas de Produtos por Mês")
plt.yticks(rotation=45)

#Exibindo os valores nas barras
#A função enumerate(valores) gera indices e valores da lista valores.
for i, v in enumerate(vendas):
    plt.text(v + 2, i, str(v), va='center', fontsize=12, fontweight='bold')


#Exibindo o grafico
plt.tight_layout()
plt.show()