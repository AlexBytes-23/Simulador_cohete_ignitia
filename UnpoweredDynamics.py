from Parameters import g, K, h
from PoweredDynamics import powered_conditions, rk4_step

T_burn, Y_burn, V_burn, M_burn = powered_conditions

t_burn = T_burn[-1]
y_burn = Y_burn[-1]
v_burn = V_burn[-1]
m_burn = M_burn[-1]

def unpowered_state_derivatives(v, m): #### Improve this function. You could use the powered state derivatives function if you modify it. 
    """
    In the free phase, the state derivatives change. Additionally, the burnout conditions are taken as the new initial conditions. 

    Three things change after the burnout:
    
    1. The thrust term becomes zero after burnout. T = 0.

    2. The mass derivative changes. dm/dt = 0. 

    3. The burnout mass remains fixed. m = m_burn.
    """

    if m <= 0:
         raise ValueError("The initial mass must be positive.")

    dy_dt = v                         # Velocity [m/s]
    dv_dt = -g - (K * v * abs(v)) / m # Acceleration [m/s^2]
    dm_dt = 0                         # Mass remains constant [kg/s]

    return dy_dt, dv_dt, dm_dt

def unpowered_simulation(y, v, m, h, t):
     """
     Similar to the powered phase, the free phase is simulated with RK4. 
    
     The procedure is the same. The only thing that change are the initial conditions and the dynamics of the trajectory (state derivatives).
     
     The while cycle executes a step of RK4 until impact and saves the new states as well as the new time in the corresponding vectors. 

     The loop detects the intervals containing apogee and impact by checking for sign changes in velocity and position. 
     It saves the two points between which the event occurs in order to interpolate them later.

     It returns the trajectory histories and the states bracketing apogee and impact.
     """

     # Validates the step and mass.
     if h <= 0:
            raise ValueError("The time step h must be positive")

     if m <= 0:
            raise ValueError("The initial mass must be positive")

     times = [t]      # Time vector
     positions = [y]  # Position vector
     velocities = [v] # Velocity vector
     masses = [m]     # Mass vector

     # Initializes the states that will bracket apogee and impact.
     apogee_old = None
     apogee_new = None
     impact_new = None
     impact_old = None

     while y >= 0: 

          # Stores the state before advancing one step.
          y_old = positions[-1]
          v_old = velocities[-1]

          # Advances the state and saves the new values.
          y, v, m = rk4_step(y, v, m, h, unpowered_state_derivatives)

          t += h

          times.append(t)
          positions.append(y)
          velocities.append(v)
          masses.append(m)

          # Detects and stores the states bracketing apogee.
          if v_old > 0 and v <= 0:         
               i_new = len(velocities) - 1 
               i_old = i_new - 1           

               apogee_old = [times[i_old], positions[i_old], velocities[i_old]]
               apogee_new = [times[i_new], positions[i_new], velocities[i_new]]

          # Detects and stores the states bracketing impact.
          if y_old > 0 and y <= 0:     
               i_new = len(positions) - 1 
               i_old = i_new - 1          

               impact_old = [times[i_old], positions[i_old], velocities[i_old]]
               impact_new = [times[i_new], positions[i_new], velocities[i_new]]

               break

     unpowered_conditions = [times, positions, velocities, masses] # Groups the trajectory histories into one return value.

     return  unpowered_conditions, apogee_old, apogee_new, impact_old, impact_new

def interpolation_apogee_impact(apogee_old, apogee_new, impact_old, impact_new):
     """
     Estimates apogee and impact by linearly interpolating between
     the states that bracket each event.

     Returns the interpolated state at apogee and impact.
     """

     if apogee_old is None or apogee_new is None or impact_old is None or impact_new is None:            # Checks that the vectors aren't empty.
          raise ValueError("The simulation failed to bracket apogee or impact.")

     # Unpacks the vectors
     t1_apg, y1_apg, v1_apg = apogee_old
     t2_apg, y2_apg, v2_apg = apogee_new
     t1_imp, y1_imp, v1_imp = impact_old
     t2_imp, y2_imp, v2_imp = impact_new

     # Stops if the old and new points have the same value since it would cause a division by zero.
     if v1_apg == v2_apg:
          raise ValueError("Error: division by zero. The apogee velocities can't have the same value.")
     
     if y1_imp == y2_imp:
          raise ValueError("Error: division by zero. The impact positions can't have the same value.")

     # Calculates the fractions required for each interpolation.
     alpha = v1_apg / (v1_apg - v2_apg)
     beta = y1_imp / (y1_imp - y2_imp)

     # Executes the interpolation for each event.
     t_apogee = t1_apg + alpha * (t2_apg - t1_apg)
     y_apogee = y1_apg + alpha * (y2_apg - y1_apg)
     v_apogee = 0

     t_impact = t1_imp + beta * (t2_imp - t1_imp)
     y_impact = 0
     v_impact = v1_imp + beta * (v2_imp - v1_imp)

     # Stores the interpolated state for each event.
     apogee = (t_apogee, y_apogee, v_apogee)
     impact = (t_impact, y_impact, v_impact)
     
     return apogee, impact

unpowered_conditions, apogee_old, apogee_new, impact_old, impact_new = unpowered_simulation(y_burn, v_burn, m_burn, h, t_burn)
apogee, impact = interpolation_apogee_impact(apogee_old, apogee_new, impact_old, impact_new)