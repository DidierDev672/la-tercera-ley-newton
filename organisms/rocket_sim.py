import numpy as np
import logging

logger = logging.getLogger(__name__)

def simulate_rocket(m0, mass_flow_rate, exhaust_velocity, burn_time, dt=0.1):
    """
        Simula el movimiento lineal de un cohete que expulsa masa.
        m0: masa inicial (kg)
        mass_flow_rate: masa expulsada por segundo (kg/s) >0
        exhaust_velocity: velocidad de escape relativa al cohete (m/s)
        burn_time: tiempo de combustión (s)
        dt: paso de integración (s)
        Devuelve arrays de t, mass, velocity, position
    """
    n = int(np.ceil(burn_time / dt)) + 1
    t = np.linspace(0, burn_time, n)
    mass = np.zeros_like(t)
    v = np.zeros_like(t)
    x = np.zeros_like(t)

    mass[0] = m0
    for i in range(1, len(t)):
        dm = mass_flow_rate * dt
        if mass[i-1] - dm <= 0:
            dm = mass[i-1] - 1e-6

        impulse = dm * exhaust_velocity
        a = impulse / mass[i-1]
        v[i] = v[i - 1] + a
        x[i] = x[i - 1] + v[i - 1] * dt + 0.5 * a * dt ** 2
        mass[i] = mass[i - 1] - dm
        logger.debug("t=%.2f m=%.3f dm=%.6f a=%.6f v=%.3f", t[i], mass[i], dm, a, v[i])
    return t, mass, v, x