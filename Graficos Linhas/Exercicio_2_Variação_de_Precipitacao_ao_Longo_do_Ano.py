#A tabela a seguir mostra a precipitação mensal (em mm) em uma cidade ao longo de 2024: 
import matplotlib.pyplot as plt

#Dados para a linha
mes = ['Janeiro', 'Feveiro', 'Marco', 'Abril', 'Maio', 'Junho']
precipitacao = [120, 85, 95, 70, 50, 40] 

#Criando grafico
plt.figure(figsize=(6, 4))
plt.plot(mes, precipitacao, marker='o', markerfacecolor= 'black' , color='b',label='Tempratura em °C', linestyle ='--')

#Adicionando Rotulos, titulo e legenda
plt.xlabel('Meses')
plt.ylabel(' Precipitação (mm)')
plt.title('Variação de Precipitação ao Longo do Ano ')
plt.xticks(mes)
plt.yticks(precipitacao)
plt.legend()
plt.grid(True, linestyle="--", alpha=0.3, color='grey')

#Exibindo o grafico
plt.show()