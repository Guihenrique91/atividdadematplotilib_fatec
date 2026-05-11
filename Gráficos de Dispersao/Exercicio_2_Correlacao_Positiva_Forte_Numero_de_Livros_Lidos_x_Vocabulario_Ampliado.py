#Você deseja analisar se há uma relação entre o número de livros que uma pessoa lê e a
#quantidade de novas palavras que ela aprende. Coletou-se os seguintes dados:

import matplotlib.pyplot as plt
import numpy as np

#Eixo X
livros_lidos = [5, 3, 8, 6, 10, 4, 7, 9, 2, 1]

#Eixo Y
palavras_aprendidas = [100, 60, 150, 120, 200, 80, 130, 180, 50, 20]

#Criando o grafico de disperção
plt.style.use('fivethirtyeight')
plt.figure(figsize=(11, 6))

plt.scatter( livros_lidos, palavras_aprendidas, c=palavras_aprendidas, cmap='RdYlGn' , alpha=1, edgecolors='k', marker='s', s=100)

#Adicionando rotulos e titulos
plt.xlabel('Livros Lidos')
plt.ylabel('Novas Palavras')
plt.title('Relação: Leitura vs Vocabulário')

#Exibindo o grafico
plt.colorbar( label= 'Palavras Aprendidas')
plt.grid(True, linestyle= '--', alpha=0.5)
plt.tight_layout()
plt.show()