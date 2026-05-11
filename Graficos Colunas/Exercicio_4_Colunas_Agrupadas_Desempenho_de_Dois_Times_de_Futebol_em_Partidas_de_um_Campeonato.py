#Os dados mostram o número de gols marcados por dois times em cinco partidas de um
#campeonato:
#Partida Gols Time A Gols Time B
#Jogo 1|           2|         1|
#Jogo 2|           3|         2|
#Jogo 3|           1|         0|
#Jogo 4|           2|         3|
#Jogo 5|           4|         1|


import matplotlib.pyplot as plt
import numpy as np

#Definição dos dados

jogos = ['Jogo 1', 'Jogo 2', 'Jogo 3', 'Jogo 4 ','Jogo 5']
x = np.arange(len(jogos))

gols_time_a = [2, 3, 1, 2, 4]
gols_time_b = [1, 2, 0, 3, 1]

width = 0.35 # Largura das Barras
plt.style.use('fivethirtyeight')
plt.figure(figsize=(12, 6))

#Criando o grafico de barras agrupadas
plt.bar(x - width*0.5, gols_time_a, width, color='black', label='Time A')
plt.bar(x + width*0.5, gols_time_b, width, color='green', label='Time B')


#Personalizando rotulos e titulo
plt.xticks(x, jogos)
plt.title('Desempenho de Dois Times de Futebol em Partidas' , fontsize=20, fontweight='bold', pad=20)
plt.xlabel("Jogos", fontsize=16)
plt.ylabel("Gols", fontsize=16)
plt.legend(title="Times", bbox_to_anchor=(1.05, 1), loc='upper left')
plt.yticks(range(0, 7))

plt.annotate('Melhor Partida Time A', 

             xy=(4 - width*0.5, 4),  
             xytext=(2.5, 5.5),
             arrowprops=dict(facecolor='black', shrink=0.03),
             fontsize=10,
             fontweight='bold')

plt.annotate('Melhor Partida Time B', 

             xy=(3.1, 3),  
             
             # xytext: Onde o texto vai "flutuar". 
             # X=3 (perto do jogo 4) e Y=5.5 (acima das barras).
             xytext=(2.5, 3.5),
             arrowprops=dict(facecolor='black', shrink=0.03),
             fontsize=10,
             fontweight='bold')

#Exibir grafico
plt.tight_layout()
plt.show()