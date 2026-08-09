import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

def f(x, y):
    return (6*x - 3*x*y)/(x**2 + 1)

x = np.linspace(-5, 5, 20)
y = np.linspace(-5, 5, 20)
X, Y = np.meshgrid(x, y)

U = np.ones_like(X)
V = f(X, Y)
N = np.sqrt(U**2 + V**2)
U, V = U/N, V/N

plt.figure(figsize=(10, 6))
plt.quiver(X, Y, U, V)

xx = np.linspace(-5, 5, 500)

for C in np.arange(-4, 5, 1):
    yy = 1.5 + C/(xx**2 + 1)**1.5
    plt.plot(xx, yy)

yy = 1.5 - 0.5/(xx**2 + 1)**1.5
plt.plot(xx, yy, linewidth=3, label="Solución particular")
plt.scatter(0, 0, s=60)

plt.xlim(-5, 5)
plt.ylim(-5, 5)
plt.xlabel("x")
plt.ylabel("y")
plt.title("1d")
plt.grid()
plt.legend()
plt.show()
