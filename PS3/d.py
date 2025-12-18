import numpy as np
import matplotlib.pyplot as plt

Nu = 3**100
kf = 10
epsilon = 315
T = np.linspace(250, 450, 500)

kB = 8.314e-3
beta = 1/(kB*T)

ku = kf*np.exp(-beta*epsilon)

Pu = Nu*ku/(Nu*ku+kf) + kf/(Nu*ku+kf)*np.exp(-(Nu*ku+kf)*1000000)

plt.plot(T, Pu, label='Pu_eq(t)')
plt.xlabel('Temperature (K)')
plt.ylabel('Unfolded Probability')
plt.legend()
plt.show()