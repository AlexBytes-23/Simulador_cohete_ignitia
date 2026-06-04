import math

tq = 4 # tiempo de quemado [s]
# yq = # altura al final del quemado [m]
# vq = # velocidad al final del quemado [m/s]

p = 1.01 # Densidad del aire gdl [kg / m^3]
Cd = 0.30 # Coeficiente de arrastre
D = 0.25 # Diametro [m]
r = D/2 # Radio [m]
A = r**2 * math.pi # Area transversal [m^2]

m = 5 # masa después del quemado [kg]
K = 1/2 * p * Cd * A # Fuerza de arrastre [N]
g = 9.81 # gravedad [m/s^2]

print(K)