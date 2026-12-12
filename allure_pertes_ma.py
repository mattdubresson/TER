import matplotlib.pyplot as plt
import numpy as np

def f(x):
    return (1-x**2+3/8*x**4)/x**2

x = np.linspace(0.4,1,50)

plt.scatter(x,f(x))
plt.grid()
plt.xlabel('ma (s.u.)')
plt.ylabel('wHF (u.a.)')
plt.show()