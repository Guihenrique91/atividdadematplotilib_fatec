#Você é responsável por analisar a relação entre o tempo de estudo dos alunos e as suas
#respectivas notas em uma prova. Para isso, você coletou os seguintes dados de um grupo
#de 10 alunos:

import matplotlib.pyplot as plt

horas_estudo = [2, 3, 4, 5, 1, 6, 7, 8, 2, 5]
notas_prova = [50, 55, 65, 70, 40, 75, 85, 90, 48, 68]

#Criando o grafico de disperção
plt.style.use('classic')
plt.figure(figsize=(11, 6))
plt.scatter( horas_estudo, notas_prova, c=notas_prova, cmap='viridis' , alpha=1, edgecolors='k')

#Adicionando rotulos e titulos
plt.xlabel( 'Horas de Estudo')
plt.ylabel('Notas da prova')
plt.title( 'Correlação Positiva Forte')

#Exibindo o grafico
plt.colorbar( label= 'Valores das Notas')
plt.grid(True, linestyle= '--', alpha=0.5)
plt.show()