from Parametros import g, K


def aceleracion_libre(v, mq, K_actual=K):
    """
    Calcula la aceleración del cohete durante la fase libre.

    La misma función sirve para:
    - subida sin paracaídas, usando K_actual = K
    - bajada con paracaídas, usando K_actual = K_descenso

    a(v) = -g - (K_actual/mq) * v * abs(v)
    """

    if mq <= 0:
        raise ValueError("La masa al burnout debe ser positiva.")

    if K_actual < 0:
        raise ValueError("K_actual no puede ser negativa.")

    if g <= 0:
        raise ValueError("g debe ser positiva.")

    return -g - (K_actual / mq) * v * abs(v)

def derivadas_estado(y, v, mq, K_actual=K):
    """
    Calcula las derivadas del estado durante la fase libre.

    dy/dt = v
    dv/dt = a(v)
    """

    dy_dt = v
    dv_dt = aceleracion_libre(v, mq, K_actual)

    return dy_dt, dv_dt

def paso_rk4(y, v, dt, mq, K_actual=K):
    """
    Avanza el estado del cohete un intervalo dt usando Runge-Kutta de cuarto orden.
    """

    if dt <= 0:
        raise ValueError("dt debe ser positivo.")

    # k1
    k1_y, k1_v = derivadas_estado(y, v, mq, K_actual)

    # k2
    k2_y, k2_v = derivadas_estado(
        y + 0.5 * dt * k1_y,
        v + 0.5 * dt * k1_v,
        mq,
        K_actual
    )

    # k3
    k3_y, k3_v = derivadas_estado(
        y + 0.5 * dt * k2_y,
        v + 0.5 * dt * k2_v,
        mq,
        K_actual
    )

    # k4
    k4_y, k4_v = derivadas_estado(
        y + dt * k3_y,
        v + dt * k3_v,
        mq,
        K_actual
    )

    y_nueva = y + (dt / 6) * (
        k1_y + 2 * k2_y + 2 * k3_y + k4_y
    )

    v_nueva = v + (dt / 6) * (
        k1_v + 2 * k2_v + 2 * k3_v + k4_v
    )

    return y_nueva, v_nueva

def simular_hasta_apogeo(t_inicial, y_inicial, v_inicial, mq, dt=0.001, K_actual=K):
    """
    Simula la fase libre de subida desde el burnout hasta el apogeo.

    Durante esta fase:
    - no hay empuje
    - no hay paracaídas
    - se usa el arrastre normal del cohete

    La simulación se detiene cuando la velocidad cruza de positiva a negativa.
    En ese punto se interpola para estimar el instante donde v = 0.

    Retorna:
    tiempos, posiciones, velocidades
    """

    if dt <= 0:
        raise ValueError("dt debe ser positivo.")

    if mq <= 0:
        raise ValueError("mq debe ser positiva.")

    if v_inicial < 0:
        raise ValueError("La velocidad inicial ya es negativa. No hay subida hacia apogeo.")

    tiempos = [t_inicial]
    posiciones = [y_inicial]
    velocidades = [v_inicial]

    t = t_inicial
    y = y_inicial
    v = v_inicial

    while v > 0:
        y_nueva, v_nueva = paso_rk4(y, v, dt, mq, K_actual)
        t_nuevo = t + dt

        if v_nueva <= 0:
            fraccion = v / (v - v_nueva)

            t_apogeo = t + fraccion * dt
            y_apogeo = y + fraccion * (y_nueva - y)

            tiempos.append(t_apogeo)
            posiciones.append(y_apogeo)
            velocidades.append(0.0)

            break

        tiempos.append(t_nuevo)
        posiciones.append(y_nueva)
        velocidades.append(v_nueva)

        t = t_nuevo
        y = y_nueva
        v = v_nueva

    return tiempos, posiciones, velocidades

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