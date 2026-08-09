import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

def f(x, y):
    return x*np.exp(y)

x = np.linspace(-3, 3, 20)
y = np.linspace(-3, 2, 20)
X, Y = np.meshgrid(x, y)

U = np.ones_like(X)
V = f(X, Y)
N = np.sqrt(U**2 + V**2)
U, V = U/N, V/N

plt.figure(figsize=(10, 6))
plt.quiver(X, Y, U, V)

xx = np.linspace(-3, 3, 500)

for y0 in np.arange(-3, 2, 1):
    sol = solve_ivp(f, [-3, 3], [y0], t_eval=xx)
    plt.plot(sol.t, sol.y[0])

sol = solve_ivp(f, [-3, 3], [0], t_eval=xx)
plt.plot(sol.t, sol.y[0], linewidth=3, label="Solución particular")
plt.scatter(0, 0, s=60)

plt.xlim(-3, 3)
plt.ylim(-3, 2)
plt.xlabel("x")
plt.ylabel("y")
plt.title("1e")
plt.grid()
plt.legend()
plt.show()
