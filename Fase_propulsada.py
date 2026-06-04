import math
from Parametros import U, mdot, K, g, m0, tq, y0

def masa(t):
    # Calcula la masa del cohete en función del tiempo durante la fase propulsada.
    return m0 - mdot*t

def velocidad(t):
    # Calcula la velocidad del cohete durante la fase propulsada

    mt = masa(t)

    if K == 0:
        raise ValueError("K no puede ser cero en esta ecuación.")
    
    if mdot == K:
        raise ValueError("mdot no puede ser igual a K porque mdot - K queda en cero.")
    
    if mt <= 0:
        raise ValueError("La masa m(t) debe sere positiva.")

    termino1 = (U * mdot / K) * (1 - (mt / m0) ** (K / mdot))

    termino2 = (g * mt / (mdot - K)) * (1 - (mt / m0) ** (K / mdot - 1))

    V = termino1 + termino2

    return V

def posicion(t):
    # Calcula la posición vertical del cohete durante la fase propulsada.

    if K == 0:
        raise ValueError("K no puede ser cero en esta ecuación.")
    
    if mdot == 0:
        raise ValueError("mdot no puede ser cero.")
    
    if mdot == K:
        raise ValueError("mdot no puede ser igual a K porque mdot - K queda en cero.")
    
    if mdot ** 2 == K ** 2:
        raise ValueError("mdot^2 no puede ser igual a K^2 porque mdot^2 - K^2 queda en cero.")
    
    base = 1 - (mdot * t) / m0
    
    if base <= 0:
        raise ValueError("La base 1 - mdot * t / m0 debe ser positiva")
    
    termino1 = y0
    
    termino2 = (U * mdot * t) / K

    coeficiente = ((U * mdot * m0)/(K * (K + mdot)) + (g * m0 *+ 2) / (mdot ** 2 - K **2))

    potencia = K / mdot + 1

    termino3 = coeficiente * (1 - base ** potencia)

    termino4 = (g / (mdot - K)) * (m0 * t - (mdot * t ** 2) / 2)

    y = termino1 + termino2 - termino3 + termino4

    return y

def condiciones_burnout():
    # Calcula altura y velocidad al final del tiempo de quemado.

    vq = velocidad(tq)
    yq = posicion(tq)

    print(vq)
    print(yq)

    return yq, vq

vq = velocidad(tq)
yq = posicion(tq)
mq = masa(tq)