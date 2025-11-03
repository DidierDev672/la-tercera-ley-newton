import logging
from molecules.body import Body

logger = logging.getLogger(__name__)

def elastic_collision_1d(a: Body, b: Body):
    """
    Colisión elástica unidimensional entre dos cuerpos.
    Devuelve las nuevas velocidades (actualiza objetos).
    Fórmulas basadas en conservación de momentum y energía cinética.
    """
    m1, m2 = a.mass, b.mass
    u1, u2 = a.velocity, b.velocity

    v1 = (u1*(m1 - m2) + 2*m2*u2) / (m1 + m2)
    v2 = (u2*(m2 - m1) + 2*m1*u1) / (m1 + m2)

    logger.info("Colisión elástica: %s u1=%.3f, %s u2=%.3f → v1=%.3f, v2=%.3f",
                a.name, u1, b.name, u2, v1, v2)

    a.velocity = v1
    b.velocity = v2
    return v1, v2

def inelastic_collision_1d(a: Body, b: Body):
    """
    Colisión perfectamente inelástica: los cuerpos quedan pegados.
    """
    m1, m2 = a.mass, b.mass
    u1, u2 = a.velocity, b.velocity
    v = (m1*u1 + m2*u2) / (m1 + m2)
    logger.info("Colisión inelástica: velocidades antes %.3f, %.3f → común v=%.3f", u1, u2, v)
    a.velocity = v
    b.velocity = v
    return v