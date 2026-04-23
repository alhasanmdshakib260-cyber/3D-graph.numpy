import numpy as np
import matplotlib.pyplot as plt

# Grid setup
x = np.linspace(-10, 10, 400)
y = np.linspace(-5, 5, 200)
X, Y = np.meshgrid(x, y)

# Empty Z
Z = np.zeros_like(X)

# Letter H
H = (
    ((X > -9) & (X < -8) & (Y > -3) & (Y < 3)) |
    ((X > -6) & (X < -5) & (Y > -3) & (Y < 3)) |
    ((X > -9) & (X < -5) & (Y > -0.5) & (Y < 0.5))
)

# Letter I
I = (
    ((X > -3) & (X < -2) & (Y > -3) & (Y < 3))
)

# Letter M
M = (
    ((X > 0) & (X < 1) & (Y > -3) & (Y < 3)) |
    ((X > 3) & (X < 4) & (Y > -3) & (Y < 3)) |
    ((X > 1) & (X < 3) & (Y > 1) & (Y < 3))
)

# Letter U
U = (
    ((X > 6) & (X < 7) & (Y > -3) & (Y < 2)) |
    ((X > 9) & (X < 10) & (Y > -3) & (Y < 2)) |
    ((X > 6) & (X < 10) & (Y > -3) & (Y < -2))
)

# Combine letters
Z[H | I | M | U] = 5   # height of text

# 3D Plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z)

ax.set_title("3D HIMU Text")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Height")

plt.show()