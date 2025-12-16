# PHYS 320 Problem Set 1
# part a.

import random
import matplotlib.pyplot as plt
import numpy as np

dt = 1e-5 #s
L = 1000 #nm
a = 1 # nm
D = 1e4 #nm^2/s

N=L/a #1000
i_0 = N/2 #500 

# Probability of jumping
w=D/a**2

def simulate(t):
    i = i_0
    time = 0
    while time<t:
        rng = random.random()

        #Left
        if rng < w*dt:
            i = (i-1)%N
        #Right      
        elif rng < 2*w*dt:
            i = (i+1)%N
        #Stationary: continue
        time += dt
    return i
    
# Calculate MSD
simulations = 1000 # Change if needed
ts = range(50,500,50) # timesteps chosen to iterate over
msds = []
def calculate_msd():
    
    for steps in ts:
        t = steps * dt # convert to multiples of 10^-5 s
        d_squares = []
        for s in range(simulations):
            i = simulate(t)
            d_squares.append((i-i_0)**2)

        msds.append(a**2*np.mean(d_squares))
    print(msds)
    
    #Sanity check
    for i, steps in enumerate(ts):
        print(f"MSD: {msds[i]} nm^2 for time: {steps/10} microseconds")
        print(f"Expected MSD: {2*D*steps*dt} nm^2")
        print()




if __name__ == "__main__":
    calculate_msd()
    times = [t/10 for t in ts] # Convert to microseconds
    plt.plot(times, msds, 'o')
    plt.xlabel('Time (microseconds)')
    plt.ylabel('Mean Squared Displacement (nm^2)')
    plt.title('Mean Squared Displacement vs Time for 1D Random Walk')
    plt.show()

   


        


