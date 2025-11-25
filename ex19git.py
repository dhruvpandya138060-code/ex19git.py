import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import dlti
from sympy import symbols, Sum, oo, simplify
def z_transform_unit_step():
    n, z = symbols('n z')
    u_n = 1  # unit step
    U_z = Sum(u_n * z**(-n), (n, 0, oo))
    U_z = simplify(U_z.doit())
    print("Z-transform of unit step u[n]:")
    print(U_z)
    return U_z
def analyze_system(num, den):
    zeros = np.roots(num)
    poles = np.roots(den)
    print("\nSystem H(z):")
    print("Zeros:", zeros)
    print("Poles:", poles)
    stable = all(np.abs(p) < 1 for p in poles)
    print("Stability:", "Stable" if stable else "Unstable")
    plt.figure(figsize=(6,6))
    plt.scatter(np.real(zeros), np.imag(zeros), marker='o', label='Zeros')
    plt.scatter(np.real(poles), np.imag(poles), marker='x', label='Poles')
    circle = plt.Circle((0,0),1,color='black',fill=False,linestyle='--')
    plt.gca().add_artist(circle)
    plt.title("Pole-Zero Plot")
    plt.xlabel("Re")
    plt.ylabel("Im")
    plt.grid()
    plt.axis('equal')
    plt.legend()
    plt.show()
z_transform_unit_step()
num = [0.5, -0.8, 0.63]  # expand 0.5*(z-0.7)*(z-0.9)
den = [1, -1.0, 0.24]    # expand (z-0.6)*(z-0.4)
analyze_system(num, den)
