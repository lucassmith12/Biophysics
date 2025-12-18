import numpy as np
import matplotlib.pyplot as plt

N = 1000
mu = 0.0001
s = [-0.05, 0, 0.05]
x = np.linspace(-5, 5, 100)

for s_val in s:
    U = -2*N*(mu*np.log(x*(1-x)) + s_val*x) + np.log(x*(1-x)/(4*N**2))

    plt.plot(x, U, label = "U(x)")
    plt.xlabel('Mutant proportion of pop. (x)')
    plt.ylabel('U(x)')
    plt.title(f'U(x) with s = {s_val}')
    plt.legend()
    plt.show()
