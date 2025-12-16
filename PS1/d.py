# PHYS 320 Problem Set 1
# part d.

import random
import numpy as np

dt = 1e-5 #s
tau_3D = 8e-3 #s
L = 1000 #nm
a = 1 # nm
D = 1e4 #nm^2/s

N=L/a #1000

# Probability of jumping
w=D/a**2

target = 0


def search(y):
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
        #3D
        elif rng < 2*w*dt + y*dt:
            time += tau_3D
            i = random.randint(0,int(N))
            continue
        #Stationary: continue
        time += dt
    
def average_search_time(y):
    times = []   
    for i in range(500):
        t = search(y)
        times.append(t)
        print(f"Gamma={y} run: {i} took {t} seconds")
    return np.mean(times)


if __name__ == "__main__":
    y1 = average_search_time(1)
    y10 = average_search_time(10)
    y100 = average_search_time(100)
    y1000 = average_search_time(1000)
    print(f"Average search time gamma=1: {y1} seconds")
    print(f"Average search time gamma=10: {y10} seconds")
    print(f"Average search time gamma=100: {y100} seconds")
    print(f"Average search time gamma=100: {y1000} seconds")



   


        


