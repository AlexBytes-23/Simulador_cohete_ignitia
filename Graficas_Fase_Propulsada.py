import numpy as np
import matplotlib.pyplot as plt

from Parametros import tq
from Fase_propulsada import posicion, velocidad, condiciones_burnout

tiempos = np.linspace(0, tq, 300) # Crear arreglo de tiempos desde 0 hasta tq

# Evaluar funciones
posiciones = [posicion(t) for t in tiempos]
velocidades = [velocidad(t) for t in tiempos]

yq, vq = condiciones_burnout() # Punto de burnout

# -----------------------------
# Gráfica de posición vs tiempo
# -----------------------------

plt.figure(figsize = (8, 5))
plt.plot(tiempos, posiciones, label = 'y(t)')
plt.scatter([tq], [yq], label = 'Burnout')
plt.xlabel('Tiempo [s]')
plt.ylabel('Posición [m]')
plt.title('Posición del cohete durante la fase propulsada')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# ------------------------------
# Gráfica de velocidad vs tiempo
# ------------------------------

plt.figure(figsize = (8, 5))
plt.plot(tiempos, velocidades, label = 'v(t)')
plt.scatter([tq], [vq], label = 'Burnout')
plt.xlabel('Tiempo [s]')
plt.ylabel('Velocidad [m/s]')
plt.title('Velocidad del cohete durante la fase propulsada')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()