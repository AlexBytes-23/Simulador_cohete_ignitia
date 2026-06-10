import math

# Iacanga, Brazil

# Constantes físicas / ambiente
p = 1.17     # densidad del aire en GDL [kg/m^3]
g = 9.81     # gravedad [m/s^2]

# Parámetros del cohete
Cd = 0.50    # coeficiente de arrastre del cohete [-]
D = 0.0889     # diámetro del cohete [m]
r = D / 2
A = math.pi * r**2
K = 0.5 * p * Cd * A

# Parámetros de masa y propulsión
tq = 1.2       # tiempo de quemado [s]
m0 = 7.3735    # masa inicial [kg]
mdot = 0.9865  # pérdida de masa [kg/s]
m = 6.3545     # masa después del quemado [kg]
U = 1368       # velocidad efectiva de eyección [m/s]

# Condición inicial
y0 = 0       # posición inicial [m]

# Parámetros del paracaídas
Cd_paracaidas = 1.5
D_paracaidas = 0.75
r_paracaidas = D_paracaidas / 2
A_paracaidas = math.pi * r_paracaidas**2
K_paracaidas = 0.5 * p * Cd_paracaidas * A_paracaidas

# Arrastre total durante el descenso
K_descenso = K + K_paracaidas