import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)

@dataclass
class Body:
    name: str
    mass: float  # kg
    velocity: float = 0.0  # m/s
    position: float = 0.0  # m

    def momentum(self) -> float:
        return self.mass * self.velocity

    def apply_impulse(self, impulse: float):
        """Cambia la velocidad según impulso (J = m * dv)."""
        if self.mass <= 0:
            raise ValueError("Masa debe ser positiva")
        dv = impulse / self.mass
        logger.info("%s recibe impulso %.6f N·s → Δv=%.6f m/s", self.name, impulse, dv)
        self.velocity += dv