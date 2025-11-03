# 🔥Simulación de Colisión Elástica entre Dos objetos (Python + Numpy + Matplotlib)

## 🧠 Introducción

Este proyecto demuestra la **Tercera Ley de Newton** (acción y reacción) y la **conservación de la masa**

La simulación está hecha con **Python**, utilizando:
- **Numpy** para el cálculo numérico.
- **Matplotlib** para la visualización animada del movimiento.

---
## ⚙️ Fundamento Físico

### 💧 Tercera Ley de Newton
> A toda acción siempre se opone una reacción de igual magnitud y en sentido contrario.

Cuando dos cuerpos colisionan, cada uno ejerce una fuerza sobre el otro. Esta fuerza son **igual**

### 💧 Colisión Elástica
En una colisión elástica:
- Se conserva **el momento lineal**.
- Se conserva **la energía cinética**
Las nuevas velocidades después del choque son:


\[
v_1' = \frac{(m_1 - m_2)v_1 + 2m_2v_2}{m_1 + m_2}
\]
\[
v_2' = \frac{(m2 - m_1)v_2 + 2m_1v_1}{m_1 + m_2}
\]