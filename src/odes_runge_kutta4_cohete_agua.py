import numpy as np
import matplotlib.pyplot as plt

def rocket_dynamics(t, y, params):
    """
    Ecuaciones diferenciales del cohete de agua a presión.
    y[0] = velocidad (v)
    y[1] = masa del agua restante (m_w)
    """
    v, m_w = y
    m_c, A, rho_w, P0, Patm, Cd, rho_air, m_w0 = params
    
    if m_w > 0:
        P = P0 * (m_w / params[-1]) ** (1.4)  # Aproximación isotérmica
        v_jet = np.sqrt(2 * (P - Patm) / rho_w)  # Velocidad de salida del agua
        dm_w_dt = -Cd * A * np.sqrt(2 * rho_w * (P - Patm))  # Pérdida de masa del agua
        dv_dt = (-dm_w_dt * v_jet) / (m_c + m_w)  # Cambio en la velocidad del cohete
    else:
        dm_w_dt = 0
        dv_dt = -9.81  # Gravedad después de la fase de empuje
    
    return np.array([dv_dt, dm_w_dt])

def runge_kutta4(f, y0, t, params):
    """Implementación del método de Runge-Kutta de cuarto orden"""
    n = len(t)
    y = np.zeros((n, len(y0)))
    y[0] = y0
    
    for i in range(n - 1):
        dt = t[i + 1] - t[i]
        k1 = f(t[i], y[i], params)
        k2 = f(t[i] + dt/2, y[i] + dt * k1 / 2, params)
        k3 = f(t[i] + dt/2, y[i] + dt * k2 / 2, params)
        k4 = f(t[i] + dt, y[i] + dt * k3, params)
        y[i + 1] = y[i] + (dt / 6) * (k1 + 2*k2 + 2*k3 + k4)
    
    return y

# Parámetros del cohete
m_c = 0.2  # Masa del cohete vacío (kg)
A = 0.001  # Área de la boquilla (m^2)
rho_w = 1000  # Densidad del agua (kg/m^3)
P0 = 500000  # Presión inicial en la botella (Pa)
Patm = 101325  # Presión atmosférica (Pa)
Cd = 0.8  # Coeficiente de descarga
rho_air = 1.225  # Densidad del aire (kg/m^3)
m_w0 = 0.3  # Masa inicial del agua (kg)

t = np.linspace(0, 2, 1000)  # Tiempo de simulación
y0 = np.array([0, m_w0])  # Condiciones iniciales
params = (m_c, A, rho_w, P0, Patm, Cd, rho_air, m_w0)

sol = runge_kutta4(rocket_dynamics, y0, t, params)
velocidad = sol[:, 0]

plt.plot(t, velocidad)
plt.xlabel('Tiempo (s)')
plt.ylabel('Velocidad (m/s)')
plt.title('Velocidad del cohete vs. tiempo')
plt.grid()
plt.show()