#!/usr/bin/env python3
"""
Example: Building wall heat transfer analysis
"""
import sys
sys.path.insert(0, '.')

from src.walls import CompositeWall
import matplotlib.pyplot as plt

print("=" * 60)
print("Example: Building Wall Heat Transfer")
print("=" * 60)

# Create wall
wall = CompositeWall()

# Add layers (typical building wall)
wall.add_layer(0.01, 0.8, "Interior Drywall")      # 10mm drywall
wall.add_layer(0.15, 0.04, "Fiberglass Insulation") # 150mm insulation
wall.add_layer(0.1, 1.0, "Concrete Block")           # 100mm concrete
wall.add_layer(0.01, 0.8, "Exterior Stucco")         # 10mm stucco

# Set boundary conditions (winter)
wall.set_inner_convection(h=10, T_fluid=20)   # Inside: 20°C, natural convection
wall.set_outer_convection(h=25, T_fluid=-10)  # Outside: -10°C, wind

# Calculate
wall.summary()

# Plot temperature profile
x, T = wall.calculate_temperature_profile()

plt.figure(figsize=(10, 6))
plt.plot(x * 1000, T, 'b-', linewidth=2)
plt.xlabel('Position (mm)')
plt.ylabel('Temperature (°C)')
plt.title('Temperature Through Building Wall')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
