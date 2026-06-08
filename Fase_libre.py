from Parametros import g, K


def aceleracion_libre(v, mq):
    # Calcula la aceleración del cohete después del burnout.

    if mq <= 0:
        raise ValueError("La masa al burnout debe ser positiva.")

    if K < 0:
        raise ValueError("K no puede ser negativa.")

    if g <= 0:
        raise ValueError("g debe ser positiva.")

    return -g - (K / mq) * v * abs(v)

def derivadas_estado(y, v, mq):
    """
    Calcula las derivadas del estado durante la fase libre.

    Estado:
    y = posición vertical [m]
    v = velocidad vertical [m/s]

    Ecuaciones:
    dy/dt = v
    dv/dt = a(v)
    """

    dy_dt = v
    dv_dt = aceleracion_libre(v, mq)

    return dy_dt, dv_dt

def paso_rk4(y, v, dt, mq):
    # Avanza el estado del cohete un intervalo dt usando Runge-Kutta de cuarto orden.

    if dt <= 0:
        raise ValueError("dt debe ser positivo.")

    # k1
    k1_y, k1_v = derivadas_estado(y, v, mq)

    # k2
    k2_y, k2_v = derivadas_estado(
        y + 0.5 * dt * k1_y,
        v + 0.5 * dt * k1_v,
        mq
    )

    # k3
    k3_y, k3_v = derivadas_estado(
        y + 0.5 * dt * k2_y,
        v + 0.5 * dt * k2_v,
        mq
    )

    # k4
    k4_y, k4_v = derivadas_estado(
        y + dt * k3_y,
        v + dt * k3_v,
        mq
    )

    y_nueva = y + (dt / 6) * (
        k1_y + 2 * k2_y + 2 * k3_y + k4_y
    )

    v_nueva = v + (dt / 6) * (
        k1_v + 2 * k2_v + 2 * k3_v + k4_v
    )

    return y_nueva, v_nueva

def simular_fase_libre(t_inicial, y_inicial, v_inicial, mq, dt=0.001, t_max=60):
    """
    Simula la fase libre del cohete después del burnout.

    La fase libre empieza en:
    t = t_inicial
    y = y_inicial
    v = v_inicial

    y termina cuando el cohete toca el suelo, es decir:
    y <= 0

    Parámetros:
    t_inicial: tiempo inicial de fase libre [s]
    y_inicial: posición inicial [m]
    v_inicial: velocidad inicial [m/s]
    mq: masa al burnout [kg]
    dt: paso de tiempo [s]
    t_max: tiempo máximo de seguridad [s]
    """

    if dt <= 0:
        raise ValueError("dt debe ser positivo.")

    if mq <= 0:
        raise ValueError("mq debe ser positiva.")

    tiempos = [t_inicial]
    posiciones = [y_inicial]
    velocidades = [v_inicial]

    t = t_inicial
    y = y_inicial
    v = v_inicial

    while t < t_max:
        y_nueva, v_nueva = paso_rk4(y, v, dt, mq)
        t_nuevo = t + dt

        # Si cruza el suelo, se interpola para terminar exactamente en y = 0
        if y_nueva <= 0:
            fraccion = y / (y - y_nueva)

            t_suelo = t + fraccion * dt
            v_suelo = v + fraccion * (v_nueva - v)

            tiempos.append(t_suelo)
            posiciones.append(0.0)
            velocidades.append(v_suelo)

            break

        tiempos.append(t_nuevo)
        posiciones.append(y_nueva)
        velocidades.append(v_nueva)

        t = t_nuevo
        y = y_nueva
        v = v_nueva

    return tiempos, posiciones, velocidades