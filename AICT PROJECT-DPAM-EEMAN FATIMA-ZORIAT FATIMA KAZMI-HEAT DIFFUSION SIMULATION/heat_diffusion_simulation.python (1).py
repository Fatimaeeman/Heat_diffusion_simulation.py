import matplotlib
matplotlib.use('TkAgg')

import numpy as np
import matplotlib.pyplot as plt

#  Inputs
size = int(input("Grid size (e.g. 50): "))
alpha = float(input("diffusion rate (e.g. 0.2): "))
steps = int(input("Number of steps (e.g. 200): "))

#  create grid 
T = np.zeros((size, size))

#  Heat source
x = int(input("Heat source X position: "))
y = int(input("Heat source Y position: "))
temp = float(input("temperature value: "))

T[x, y] = temp

# plot
plt.ion()
fig, ax = plt.subplots()

#  simulation loop
for step in range(steps):
    T_new = T.copy()

    for i in range(1, size-1):
        for j in range(1, size-1):

            #  Heat equation 
            T_new[i, j] = T[i, j] + alpha * (
                T[i+1, j] + T[i-1, j] +
                T[i, j+1] + T[i, j-1] -
                4*T[i, j]
            )

    T = T_new

    #  Showheatmap
    ax.clear()
    ax.imshow(T, cmap='inferno')
    ax.set_title(f"Step {step}")

    plt.pause(0.05)

plt.ioff()
plt.show()