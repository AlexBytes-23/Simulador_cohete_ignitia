import math

# CONSTANTS / ENVIRONMENT 
rho = 0.90  # Air density in GDL [kg/m^3]
g = 9.81    # Gravitational acceleration [m/s^2]

# ROCKET
Cd = 0.50               # Drag coefficient
D = 0.0889              # Rocket's diameter [m]
r = D / 2               # Rocket's radius [m]
A = math.pi * r**2      # Rocket's transverse area [m^2]
K = 0.5 * rho * Cd * A  # Drag constant [kg/m]

# PROPULSION AND MASS
t_burn = 1.2   # Burn time [s]
mdot = 0.9865  # Positive propellant mass-flow rate [kg/s]
U = 1368       # Effective exhaust velocity [m/s]

# INITIAL CONDITIONS AND STEP FOR RK4
t0 = 0       # Initial time [s]
y0 = 0       # Initial position [m]
v0 = 0       # Initial velocity [m/s]
m0 = 7.3735  # Initial mass [kg]

h = 0.01