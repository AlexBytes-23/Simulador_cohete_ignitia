import matplotlib.pyplot as plt
from Parameters import t_burn
from PoweredDynamics import powered_conditions
from UnpoweredDynamics import unpowered_conditions, apogee, impact

# -----------------------------
# Powered Dynamics
# -----------------------------

T_burnout, Y_burnout, V_burnout, M_burnout = powered_conditions # Unpacks the powered-flight trajectory histories.
# -----------------------------
# Unpowered Dynamics
# -----------------------------

T_free, Y_free, V_free, M_free = unpowered_conditions # # Unpacks the unpowered-flight trajectory histories.

# -----------------------------
# Union of Both Phases
# -----------------------------
# Omits the first unpowered point because it duplicates the
# burnout state already stored at the end of the powered phase.

T_merge = T_burnout + T_free[1:]
Y_merge = Y_burnout + Y_free[1:]
V_merge = V_burnout + V_free[1:]
M_merge = M_burnout + M_free[1:]

# -----------------------------
# Relevant Data
# -----------------------------
# Unpacks the interpolated apogee and impact states for reporting and plotting.

t_apogee, y_apogee, v_apogee = apogee
t_impact, y_impact, v_impact = impact

print("\n Summary of the full trajectory")
print("--------------------------------")
print("Burnout:")
print(f" — Time:{t_burn: .6f} s")
print(f" — Position:{Y_burnout[-1]: .6f} m")
print(f" — Velocity:{V_burnout[-1]: .6f} m/s")
print(f" — Mass:{M_burnout[-1]: .6f} kg")
print()
print("Apogee:")
print(f" — Time:{t_apogee: .6f} s")
print(f" — Position:{y_apogee: .6f} m")
print(f" — Velocity:{v_apogee: .6f} m/s")
print(f" — Mass:{M_burnout[-1]: .6f} kg")
print()
print("Impact:")
print(f" — Time:{t_impact: .6f} s")
print(f" — Position:{y_impact: .6f} m")
print(f" — Velocity:{v_impact: .6f} m/s")
print(f" — Mass:{M_burnout[-1]: .6f} kg")
print()

# -----------------------------
# Position Graph
# -----------------------------

plt.figure(figsize=(8, 5))

plt.plot(T_merge, Y_merge, color = "blue", linewidth = 2, label = 'Full trajectory')
plt.scatter(T_burnout[-1], Y_burnout[-1], marker = 'o', color = 'black', label = 'Burnout')
plt.scatter(t_apogee, y_apogee, marker = 'o', color = 'gray', label = 'Apogee')
plt.scatter(t_impact, y_impact, marker = 'o', color = 'purple', label = 'Impact')

plt.title('Altitude vs Time')
plt.xlabel('Time [s]')
plt.ylabel('Altitude [m]')
plt.grid(True)
plt.legend()
plt.show()

# -----------------------------
# Velocity Graph
# -----------------------------

plt.figure(figsize = (8, 5))

plt.plot(T_merge, V_merge, color = 'red', linewidth = 2, label = 'Full velocity')
plt.scatter(T_burnout[-1], V_burnout[-1], marker = 'o', color = 'black', label = 'Burnout')
plt.scatter(t_apogee, v_apogee, marker = 'o', color = 'gray', label = 'Apogee')
plt.scatter(t_impact, v_impact, marker = 'o', color = 'purple', label = 'Impact')

plt.title('Velocity vs Time')
plt.xlabel('Time [s]')
plt.ylabel('Velocity [m/s]')
plt.grid(True)
plt.legend()
plt.show()

# -----------------------------
# Mass Graph
# -----------------------------

plt.figure(figsize = (8, 5))

plt.plot(T_merge, M_merge, color = 'orange', linewidth = 2, label = 'Full mass')
plt.scatter(T_burnout[-1], M_burnout[-1], marker = 'o', color = 'black', label = 'Burnout')
plt.scatter(t_apogee, M_burnout[-1], marker = 'o', color = 'gray', label = 'Apogee')
plt.scatter(t_impact, M_burnout[-1], marker = 'o', color = 'purple', label = 'Impact')

plt.title('Mass vs Time')
plt.xlabel('Time [s]')
plt.ylabel('Mass [kg]')
plt.grid(True)
plt.legend()
plt.show()