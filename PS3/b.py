import numpy as np
import matplotlib.pyplot as plt

Nu = 3**100
kf = 10
epsilon = 315
T = 310
kB = 8.314e-3
beta = 1/(kB*T)

ku = kf*np.exp(-beta*epsilon)

t = np.linspace(0, 1, 500)
Pu = Nu*ku/(Nu*ku+kf) + kf/(Nu*ku+kf)*np.exp(-(Nu*ku+kf)*t)

plt.plot(t, Pu, label='P_u(t)')
plt.xlabel('Time (s)')
plt.ylabel('Unfolded Probability')
plt.legend()
plt.show()