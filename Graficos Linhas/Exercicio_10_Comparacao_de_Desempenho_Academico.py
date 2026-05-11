#Crie um gráfico de linha que mostre a evolução das notas de ambos os alunos ao longo do
#semestre.

import matplotlib.pyplot as plt

#Dados
prova = ['Prova 1', 'Prova 2', 'Prova 3', 'Prova 4', 'Prova 5']
aluno_a = [7.5, 8.0, 7.0, 8.5, 9.0]
aluno_b = [8.0, 7.5, 7.8, 8.2, 8.5]

#Estilo do grafico
plt.style.use('bmh')

#Plotando as linhas
plt.plot(prova, aluno_a, marker='o', label='Aluno A')
plt.plot(prova, aluno_b, marker='o', label='Aluno B')

#Personalização do grafico
plt.title(' Comparação de Desempenho Acadêmico ', fontsize=14, fontweight='bold')
plt.xlabel('Prova', fontsize =12, color='red')
plt.ylabel('Aluno', fontsize =12, color='red')
plt.xticks(fontsize=11)
plt.yticks(fontsize=11)

#Legenda melhorada
plt.legend(fontsize=12, frameon=True, framealpha=0.6, edgecolor='black')

#grade
plt.grid(True, linestyle='--', alpha=0.5)

#Exibir o grafico
plt.show()
