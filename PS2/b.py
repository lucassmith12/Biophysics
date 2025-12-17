# Problem Set 2 Part B

import matplotlib.pyplot as plt


dt = .1
t_max = 100
kp = 2e7 #k plus
km = 7e-5 #k minus
kn = 1e-2
M_tot = 5e-6
P = 0
M = 0
t = 0

x = []
ym = []
yp = []
ratio = []
while t < t_max:
    x.append(t)
    ym.append(M)
    yp.append(P)
    ratio.append(M/P if P != 0 else 0)
    P += dt*(km*M - 3*km*P + kn*(M_tot - M)**2)
    M += dt*(2*kp*(M_tot - M)*P - 2*km*P + 2*kn*(M_tot - M)**2)
    


    t += dt

plt.xlabel('Time (yr)')
plt.ylabel('Concentration M(t) (M)')

plt.plot(x, ym, label='M(t)')
plt.legend()
plt.show()

plt.xlabel('Time (s)')
plt.ylabel('Concentration P(t) (M)')

plt.plot(x, yp, label='P(t)')
plt.legend()

plt.show()

plt.xlabel('Time (s)')
plt.ylabel('Ratio M/P')
plt.legend()


plt.plot(x, ratio, label='M(t)/P(t)')
plt.show()
