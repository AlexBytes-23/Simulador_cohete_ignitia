import math

tq = 4  # tiempo de quemado [s]

p = 1.01  # densidad del aire en GDL [kg/m^3]

# Parámetros del cohete
Cd = 0.30  # coeficiente de arrastre del cohete [-]
D = 0.25  # diámetro del cohete [m]
r = D / 2
A = math.pi * r**2
K = 0.5 * p * Cd * A

# Parámetros de masa y propulsión
m = 5      # masa después del quemado [kg]
g = 9.81   # gravedad [m/s^2]
U = 3000   # velocidad de eyección [m/s]
mdot = 0.02  # pérdida de masa [kg/s]
m0 = 6     # masa inicial [kg]
y0 = 0     # posición inicial [m]

# Parámetros del paracaídas
Cd_paracaidas = 1.5
D_paracaidas = 0.75
r_paracaidas = D_paracaidas / 2
A_paracaidas = math.pi * r_paracaidas**2
K_paracaidas = 0.5 * p * Cd_paracaidas * A_paracaidas

# Arrastre total durante el descenso
K_descenso = K + K_paracaidas