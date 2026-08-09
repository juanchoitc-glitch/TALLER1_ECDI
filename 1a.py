import numpy as np
import matplotlib.pyplot as plt

def f(x, y):
    return -y - np.sin(x)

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
    yy = 0.5*(np.cos(xx)-np.sin(xx)) + C*np.exp(-xx)
    plt.plot(xx, yy)

yy = 0.5*(np.cos(xx)-np.sin(xx)) + 0.5*np.exp(-xx)
plt.plot(xx, yy, linewidth=3, label="Solución particular")
plt.scatter(0, 1, s=60)

plt.xlim(-5, 5)
plt.ylim(-5, 5)
plt.xlabel("x")
plt.ylabel("y")
plt.title("1a")
plt.grid()
plt.legend()
plt.show()
