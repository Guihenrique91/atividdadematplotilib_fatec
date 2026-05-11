#Crie um gráfico de linha que mostre a variação do consumo de energia ao longo do dia.

import matplotlib.pyplot as plt

#Dados para a linha
horario = ['00:00', '06:00', '12:00', '18:00', '21:00', '23:59']
cosnumo = [0.5, 1.2, 2.0, 2.5, 1.8, 1.0] 

#Criando grafico
plt.figure(figsize=(6, 4))
plt.style.use('seaborn-v0_8-muted')
plt.plot(horario, cosnumo, marker='o', markerfacecolor= 'red' , color='b',label='consumo de energia (em kWh)', linestyle ='--')

#Adicionando Rotulos, titulo e legenda
plt.xlabel('Horario')
plt.ylabel(' Consumo (kWh)')
plt.title('Consumo de Energia ao Longo do Dia ')
plt.xticks(horario)

plt.legend()
plt.grid(True, linestyle="--", alpha=0.8)

#Exibindo o grafico
plt.tight_layout()
plt.show()