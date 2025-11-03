import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# --- Configuración inicial ---
m1, m2 = 2.0, 1.0           # masas (kg)
v1, v2 = 2.0, -1.0          # velocidades iniciales (m/s)
x1, x2 = -5.0, 5.0          # posiciones iniciales (m)
dt = 0.05                   # paso de tiempo (s)
t_total = 10.0              # duración de la simulación (s)

# --- Cálculo de colisión ---
def elastic_collision(m1, v1, m2, v2):
    """Calcula las nuevas velocidades tras un choque elástico 1D."""
    v1_new = (v1*(m1 - m2) + 2*m2*v2) / (m1 + m2)
    v2_new = (v2*(m2 - m1) + 2*m1*v1) / (m1 + m2)
    return v1_new, v2_new

# --- Simulación paso a paso ---
times = np.arange(0, t_total, dt)
x1_values, x2_values = [], []

collision_done = False

for t in times:
    # Verificar colisión (cuando se tocan o cruzan)
    if not collision_done and x1 >= x2 - 1:
        v1, v2 = elastic_collision(m1, v1, m2, v2)
        collision_done = True

    # Actualizar posiciones
    x1 += v1 * dt
    x2 += v2 * dt

    # Guardar posiciones para graficar
    x1_values.append(x1)
    x2_values.append(x2)

# --- Crear animación con matplotlib ---
fig, ax = plt.subplots(figsize=(8, 4))
ax.set_xlim(-10, 10)
ax.set_ylim(-1, 1)
ax.set_xlabel("Posición (m)")
ax.set_title("Simulación de choque elástico 1D (Ley de Newton)")
ax.grid(True)

ball1, = ax.plot([], [], 'o', color='blue', markersize=15, label="Objeto 1 (m1)")
ball2, = ax.plot([], [], 'o', color='red', markersize=15, label="Objeto 2 (m2)")
ax.legend()

def init():
    ball1.set_data([], [])
    ball2.set_data([], [])
    return ball1, ball2

def update(frame):
    ball1.set_data(x1_values[frame], 0)
    ball2.set_data(x2_values[frame], 0)
    return ball1, ball2

ani = animation.FuncAnimation(fig, update, frames=len(times),
                              init_func=init, blit=True, interval=50)

plt.show()
