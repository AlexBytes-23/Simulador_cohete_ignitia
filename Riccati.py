import math
from Fase_propulsada import vq, yq, mq
from Parametros import g, K

def AlturaMaximaRiccati(mq, vq, yq, g, K):
    # Calcula la altura máxima del cohete después del burnout usando una ecuación tipo Riccati con resistencia cuadrática

    if mq <= 0:
        raise ValueError("La masa al burnout debe ser positiva.")

    if g <= 0:
        raise ValueError("La gravedad debe ser positiva.")

    if K < 0:
        raise ValueError("K no puede ser negativa.")

    if vq < 0:
        raise ValueError("La velocidad al burnout es negativa. Revisa el modelo de fase propulsada.")

    if vq == 0:
        return yq

    if K == 0:
        return yq + (vq**2) / (2 * g)

    delta_y = (mq / (2 * K)) * math.log(1 + (K * vq**2) / (mq * g))

    ymax = yq + delta_y

    return ymax

h = AlturaMaximaRiccati(mq, vq, yq, g, K)
print(h)