from Parameters import g, K, mdot, U, t_burn, y0, v0, m0

def powered_state_derivatives(v, m):
    """
    This function calculates the state derivatives.
    They're called "state derivatives" because they describe how the rocket's state is changing at one particular instant.

    The function receives the current state and returns three rates: dy/dt, dv/dt and dm/dt.
    """

    if m <= 0:
         raise ValueError("The initial mass must be positive.")

    thrust = U * mdot             # Thrust [N]
    Fd = K * v * abs(v)      # Drag [N]
    W = m * g                # Weight [N]

    dy_dt = v                # Velocity [m/s]
    dv_dt = (thrust - W - Fd) / m # Acceleration [m/s^2]
    dm_dt = -mdot            # Negative mass flow [kg/s]

    return dy_dt, dv_dt, dm_dt

def rk4_step(y, v, m, h):
    """
    This function uses a numerical method to advance the powered-flight state by one time step using RK4.
    It receives the current conditions —y, v and m— and calculates the estimated behavior of the rocket using fourth-order Runge-Kutta.

    It returns the new estimated current conditions.
    """

    f_y1, f_v1, f_m1 = powered_state_derivatives(v, m) # It evaluates the derivatives at the current conditions.

    # Then, it calculates the estimated change of each condition.

    k1_y = h * f_y1
    k1_v = h * f_v1
    k1_m = h * f_m1

    # Estimates the first midpoint state and calculates k2

    v_mid1 = v + k1_v/2 # First midpoint of the velocity state
    m_mid1 = m + k1_m/2 # First midpoint of the mass state

    f_y2, f_v2, f_m2 = powered_state_derivatives(v_mid1, m_mid1)

    k2_y = h * f_y2
    k2_v = h * f_v2
    k2_m = h * f_m2

    # Estimates the second midpoint state and calculates k3

    v_mid2 = v + k2_v/2 # Second midpoint of the velocity state
    m_mid2 = m + k2_m/2 # Second midpoint of the mass state

    f_y3, f_v3, f_m3 = powered_state_derivatives(v_mid2, m_mid2)

    k3_y = h * f_y3
    k3_v = h * f_v3
    k3_m = h * f_m3

    # Estimates the state at the last point of the step

    v_f = v + k3_v # Last point of the velocity state
    m_f = m + k3_m # Last point of the mass state

    f_y4, f_v4, f_m4 = powered_state_derivatives(v_f, m_f)

    k4_y = h * f_y4
    k4_v = h * f_v4
    k4_m = h * f_m4

    # Estimates the change of the state in the whole step

    y_new = y + 1/6 * (k1_y + 2 * k2_y + 2 * k3_y + k4_y) # New current position
    v_new = v + 1/6 * (k1_v + 2 * k2_v + 2 * k3_v + k4_v) # New current velocity
    m_new = m + 1/6 * (k1_m + 2 * k2_m + 2 * k3_m + k4_m) # New current mass

    return y_new, v_new, m_new

def powered_simulation(y, v, m, h):
    """
    This function simulates the powered state with RK4.

    It receives initial position, velocity and mass, asides from the desired step.

    It returns the time, position, velocity and mass vectors.
    """

    if h <= 0:
            raise ValueError("The time step h must be positive")
    if m <= 0:
            raise ValueError("The initial mass must be positive")

    t = 0.0 # Initial time

    times = [t] # Time vector
    positions = [y] # Position vector
    velocities = [v] # Velocity vector
    masses = [m] # Mass vector

    while t < t_burn: 
        # This cycle executes a step of RK4 until burnout and saves the new states as well as the new time in the corresponding vectors.

        t_r = t_burn - t # Remaining time

        h_step = min(h, t_r) # Uses the normal step unless burnout is closer than h.

        y, v, m = rk4_step(y, v, m, h_step) # Advances state

        t += h_step # Advances time

        # Saves new time and the other conditions
        times.append(t)      
        positions.append(y)
        velocities.append(v)
        masses.append(m)

    return times, positions, velocities, masses

time_vector, position_vector, velocity_vector, mass_vector = powered_simulation(y0, v0, m0, 0.001)

print(f" The burnout time is:{time_vector[-1]: .3f}"  f" \n The burnout position is:{position_vector[-1]: .3f}" f" \n The burnout velocity is:{velocity_vector[-1]: .3f}" f" \n The burnout mass is:{mass_vector[-1]: .3f}")