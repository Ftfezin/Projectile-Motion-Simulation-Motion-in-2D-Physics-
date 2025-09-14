import numpy as np 
import matplotlib.pyplot as plt 

#Note:
"""if a particle is projected with a speed of u at angle theta:
    
    horizontal velocity: Ux = U costheta
    veretical velocity = Uy = U sintheta
    position at time t: x(t) = Ux*t
                        y(t) = Uy*t _ 1/2 * gt^2
    Time of flight: T = 2Uy / g
    maximum height : H = Uy^2 / 2g       
    range: R = Ux * T
    """
    
U = 50
theta = 45
g = 9.8

theta_rad = np.radians(theta)
Ux = U * np.cos(theta_rad)
Uy = U * np.sin(theta_rad)

T = (2 * Uy) / g #Time of flight T
H = (Uy**2) / (2*g) #Maximum height H
R = Ux * T #Range

t = np.linspace(0,T,100)

x = Ux * t
y = Uy*t - 0.5 * g*t**2

plt.plot(x,y, label="projectile trajectory")
plt.axhline(H,color = "green", linestyle="--",label="max height")
plt.axvline(R, color="red" , linestyle="--", label="range")

plt.title("Projectile motion simulation")
plt.xlabel("horizontal distance (m)")
plt.ylabel("Vertical distance (m)")
plt.legend()
plt.grid(True)
plt.show()

print(f"Time of flight = {T:.2f} s")
print(f"Maximum Height = {H:.2f} m")
print(f"Range: {R:.2f} m")