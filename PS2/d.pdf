# Problem Set 2 Part B

import matplotlib.pyplot as plt
import numpy as np

dt = .1
t_max = 100
kp = 2e7 #k plus
km = 7e-5 #k minus
kn = 1e-2
M_tot = 5e-6
P = 0
M = 0
t = 0

kappa = np.sqrt(km*2*kp*M_tot)
A1 = 0.5*(kn*M_tot**2/2*kappa)
A2 = 0.5*((kn*M_tot)/(2*kp) - kn*M_tot**2)
ym_th = []
M_th = 0
t_lag = -1
x = []
ym = []
while t < t_max:
    x.append(t)
    ym.append(M)
    ym_th.append(M_th)
    P += dt*(km*M - 3*km*P + kn*(M_tot - M)**2)
    M += dt*(2*kp*(M_tot - M)*P - 2*km*P + 2*kn*(M_tot - M)**2)
    M_th = (kappa*A1*np.exp(kappa*t) - kappa*A2*np.exp(kappa*t) - kn*M_tot**2)/km
    if t_lag < 0 and M_th > M:
        t_lag = t
    t+=dt
print(f"Theoretical t_lag: {(1/kappa)*np.log((km*M_tot)/(kappa*A1))}")
print(f"Numerical t_lag: {t_lag}")
plt.plot(x, ym, label = "Numerical")
plt.plot(x, ym_th, label = "Theoretical")
plt.legend()
plt.xlabel("Time")
plt.ylabel("Concentration (M)")
plt.show()


# log-log plots
kms = [1e-5, 1e-4, 1e-3, 1e-2, 1e-1]
t_lags = []
for km in kms:
    kappa = np.sqrt(km*2*kp*M_tot)
    A1 = 0.5*(kn*M_tot**2/2*kappa)
    A2 = 0.5*((kn*M_tot)/(2*kp) - kn*M_tot**2)
    t_lags.append((1/kappa)*np.log((km*M_tot)/(kappa*A1)))



plt.plot(kms, t_lags, label = "t_lag vs k-")
plt.legend()
plt.xscale('log')
plt.yscale('log')
plt.legend()
plt.xlabel("k-")
plt.ylabel("t_lag")
plt.show()
    


