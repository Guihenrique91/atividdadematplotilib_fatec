#Crie um gráfico de linha que mostre a variação da temperatura ao longo dos dias da semana.

import matplotlib.pyplot as plt

#Dados para a linha
dias_semana = ['Segunda-Feira', 'Terça-Feira', 'Quarta-Feira', 'Quinta-Feira', 'Sexta-Feira', 'Sabado', 'Domingo']
temperatura = [32, 34, 33, 31, 30, 29, 28] # Numeros primos como exemplo

#Criando grafico
plt.figure(figsize=(12, 6))
plt.plot(dias_semana, temperatura, marker='o', markerfacecolor= 'red' , color='b',label='Tempratura em °C', linestyle ='--')

#Adicionando Rotulos, titulo e legenda
plt.xlabel('Dia da Semana')
plt.ylabel(' Temperatura em °C')
plt.title(' Variação da Temperatura Diária ao Longo de Uma Semana ')
plt.xticks(dias_semana)

plt.legend()
plt.grid(True, linestyle="--", alpha=0.8)

#Exibindo o grafico
plt.show()