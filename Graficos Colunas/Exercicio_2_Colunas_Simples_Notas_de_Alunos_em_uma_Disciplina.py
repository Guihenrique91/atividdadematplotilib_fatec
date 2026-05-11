#As notas de cinco alunos em uma prova de Matemática foram registradas da seguinte forma
#Aluno Nota
#João 8.0
#Maria 7.5
#Pedro 9.0
#Ana 8.5
#Lucas 7.0

import matplotlib.pyplot as plt

# Dados
aluno = ['João', 'Maria', 'Pedro', 'Ana','Lucas']
nota = [8.0, 7.5, 9.0, 8.5, 7.0]  

plt.style.use('dark_background')

#Criando o grafico de barrasw
bars = plt.bar(aluno, nota, color=['gray', 'gold', 'orange','red', 'blue'], edgecolor='black', alpha=0.7)

#Adicionando os valores no topo de cada barra
for bar in bars:
    plt.text(bar.get_x() + bar.get_width() /2, #Posição X centralizada
             bar.get_height(), #Posição Y Altura da barra
             str(bar.get_height()), #Texto exibido
             ha='center' , va='bottom', fontsize =14, fontweight='bold', color='white')

#Personalizações
plt.title("Notas de Alunos em uma Disciplina", fontsize=14, fontweight='bold')
plt.xlabel("Alunos", fontsize=12)
plt.ylabel("Notas", fontsize=12)
plt.grid(True)

# Removendo bordas desnecessárias
ax = plt.gca()
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

#Exibindo o grafico
plt.tight_layout()
plt.show()