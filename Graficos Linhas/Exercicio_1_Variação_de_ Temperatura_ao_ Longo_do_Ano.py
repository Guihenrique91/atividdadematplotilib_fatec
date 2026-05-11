#Exercício 1: Variação de Temperatura ao Longo do Ano
#Usando os dados da tabela acima, crie um gráfico de linhas com marcadores que mostre 
#a variação da temperatura ao longo dos meses. O eixo X deve representar os meses e o 
#eixo Y deve representar a temperatura média em °C.
#
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

#Dados para a linha
x = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho']
y = [25, 27, 30, 28, 24, 22] # Numeros primos como exemplo

#Criando grafico
plt.figure(figsize=(10, 5))
plt.style.use('fivethirtyeight')

plt.plot(x, y, marker='o', markerfacecolor= "#D18E6F",markeredgewidth=2, markersize=15 , color="#353537",label='Temperatura em °C', linestyle ="dotted", linewidth=3)

plt.annotate('Máxima', 
             xy=('Março', 30),      # Aponta para o ponto de Março
             xytext=('Março', 32),   # Texto fica um pouco acima e à direita
             arrowprops=dict(facecolor='black', shrink=0.03),
             fontsize=10,
             fontweight='bold')

plt.annotate('Mínima', 
             xy=('Junho', 22),      # Aponta para o ponto de Março
             xytext=('Junho', 24),   # Texto fica um pouco acima e à direita
             arrowprops=dict(facecolor='black', shrink=0.03),
             fontsize=10,
             fontweight='bold')

plt.fill_between(x, y,20, color="#030d62", alpha=0.3)

#Adicionando Rotulos, titulo e legenda
plt.xlabel('Meses')
plt.ylabel(' Temperatura em °C')
plt.title('Variação de Temperatura ao Longo do Ano ' , fontsize=16, pad=20, fontweight='bold')
plt.yticks(range(20, 35, 2))

# Removendo bordas desnecessárias
ax = plt.gca()
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.legend(frameon=False)
plt.grid( linestyle="--", alpha=0.8, axis='y')

#Exibindo o grafico
plt.tight_layout()
plt.show()

