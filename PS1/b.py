# PHYS 320 Problem Set 1
# part b.

import random
import numpy as np

dt = 1e-5 #s
L = 1000 #nm
a = 1 # nm
D = 1e4 #nm^2/s

N=L/a #1000
i_0 = N/2 #500 

# Probability of jumping
w=D/a**2

target = 0

def search():
    i = random.randint(0, int(N))
    time = 0
    while True:
        if i == target:
            return time
        rng = random.random()

        #Left
        if rng < w*dt:
            i = (i-1)%N
        #Right      
        elif rng < 2*w*dt:
            i = (i+1)%N
        #Stationary: continue

        time += dt

    
def average_search_time():
    times = []    
    for i in range(500):
        t = search()
        times.append(t)
        print(f"Run: {i} took {t} seconds")
    return np.mean(times)


if __name__ == "__main__":
    print(f"Average search time: {average_search_time()} seconds")

   


        


