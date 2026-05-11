#O consumo de energia elétrica em um prédio é influenciado pela temperatura ambiente. Os
#seguintes dados foram coletados:
import matplotlib.pyplot as plt
import numpy as np

# Estilo e Cores
plt.style.use('dark_background')
plt.figure(figsize=(10, 6))


temperatura = np.array([30, 28, 35, 25, 32, 20, 29, 24, 27, 22])
consumo_energia =np.array([500, 450, 550, 400, 520, 350, 460, 380, 430, 360])

scatter = plt.scatter(temperatura, consumo_energia, c=temperatura, cmap='coolwarm', 
            s=80, edgecolors='white', linewidth=0.5, alpha=0.8)

plt.colorbar(scatter, label="Temperatura (°C)")
plt.title("Impacto da Temperatura no Consumo de Energia", fontsize=14, pad=20)
plt.xlabel("Temperatura Ambiente (°C)")
plt.ylabel("Consumo de Energia (kWh)")
plt.grid(True, linestyle=':', alpha=0.2)

plt.legend()
plt.show()