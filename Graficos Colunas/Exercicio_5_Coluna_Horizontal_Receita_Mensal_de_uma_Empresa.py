#A receita mensal de uma empresa ao longo de 4 meses foi registrada da seguinte forma:
# Mês       |Receita (em mil reais)
# Janeiro   |200
# Fevereiro |220
# Março     |210
# Abril     |230

import matplotlib.pyplot as plt

# Dados
mes = ['Janeiro', 'Fevereiro', 'Março', 'Abril']
receita = [200, 220, 210, 230]

plt.style.use('grayscale')
plt.figure(figsize=(10, 5))

#Criando o grafico de barrasw
plt.barh(mes, receita, color=["#01032C", "#030868", "#070E97", "#0913E2"], edgecolor='black', alpha=0.7)

#Adicionando titulos e rotulos
plt.ylabel("Mes")
plt.xlabel("Receitas (em mil reais)")
plt.title("Receita Mensal de uma Empresa", fontsize=16, pad=20, fontweight='bold')
plt.yticks(rotation=45)

#Exibindo os valores nas barras
#A função enumerate(valores) gera indices e valores da lista valores.
for i, v in enumerate(receita):
    plt.text(v + 2, i, str(v), va='center', fontsize=12, fontweight='bold')

#Exibindo o grafico
plt.tight_layout()
plt.show()