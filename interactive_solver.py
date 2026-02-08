#!/usr/bin/env python3
"""
Interactive heat transfer design tool.
"""
import sys
sys.path.insert(0, '.')

from src.walls import CompositeWall
from src.fins import Fin
from src.convection import estimate_h
import matplotlib.pyplot as plt

print("=" * 70)
print("Heat Transfer Design Tool - Interactive Mode")
print("=" * 70)

print("\nChoose analysis type:")
print("1. Composite Wall Analysis")
print("2. Fin Design and Sizing")

choice = input("\nChoice (1 or 2): ").strip()

if choice == "1":
    print("\n" + "=" * 70)
    print("COMPOSITE WALL ANALYSIS")
    print("=" * 70)
    
    wall = CompositeWall()
    
    # Add layers
    print("\nAdd wall layers (press Enter when done):")
    layer_num = 1
    while True:
        print(f"\n--- Layer {layer_num} ---")
        thickness_input = input("  Thickness (mm) [Enter to finish]: ").strip()
        
        if not thickness_input:
            break
        
        try:
            thickness = float(thickness_input) / 1000  # Convert mm to m
            k = float(input("  Thermal conductivity k (W/m·K): "))
            name = input("  Layer name [default: Layer N]: ").strip() or f"Layer {layer_num}"
            
            wall.add_layer(thickness, k, name)
            print(f"  ✓ Added {name}: {thickness*1000}mm, k={k} W/m·K")
            layer_num += 1
        except ValueError:
            print("  Invalid input, skipping")
    
    if not wall.layers:
        print("\nNo layers added. Using default wall...")
        wall.add_layer(0.1, 1.0, "Concrete")
        wall.add_layer(0.05, 0.04, "Insulation")
        wall.add_layer(0.01, 0.8, "Drywall")
    
    # Boundary conditions
    print("\n" + "=" * 70)
    print("BOUNDARY CONDITIONS")
    print("=" * 70)
    
    T_inside = float(input("\nInside air temperature (°C) [default: 20]: ") or "20")
    T_outside = float(input("Outside air temperature (°C) [default: -10]: ") or "-10")
    
    print("\nInside convection coefficient:")
    print("  1. Free air (~5 W/m²·K)")
    print("  2. Forced air low (~25 W/m²·K)")
    print("  3. Custom value")
    h_in_choice = input("Choice [default: 1]: ").strip() or "1"
    
    if h_in_choice == "1":
        h_inside = 5
    elif h_in_choice == "2":
        h_inside = 25
    else:
        h_inside = float(input("Enter h value (W/m²·K): "))
    
    print("\nOutside convection coefficient:")
    print("  1. Free air (~5 W/m²·K)")
    print("  2. Forced air low (~25 W/m²·K)")
    print("  3. Forced air high (~100 W/m²·K)")
    print("  4. Custom value")
    h_out_choice = input("Choice [default: 3]: ").strip() or "3"
    
    if h_out_choice == "1":
        h_outside = 5
    elif h_out_choice == "2":
        h_outside = 25
    elif h_out_choice == "3":
        h_outside = 100
    else:
        h_outside = float(input("Enter h value (W/m²·K): "))
    
    wall.set_inner_convection(h_inside, T_inside)
    wall.set_outer_convection(h_outside, T_outside)
    
    # Calculate and display results
    print("\n" + "=" * 70)
    print("CALCULATING...")
    print("=" * 70)
    
    wall.summary()
    
    # Plot temperature profile
    print("\nGenerating temperature profile plot...")
    x, T = wall.calculate_temperature_profile()
    
    plt.figure(figsize=(10, 6))
    plt.plot(x * 1000, T, 'b-', linewidth=2)
    plt.xlabel('Position (mm)', fontsize=12)
    plt.ylabel('Temperature (°C)', fontsize=12)
    plt.title('Temperature Distribution Through Wall', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    
    # Mark layer boundaries
    position = 0
    for layer in wall.layers:
        position += layer.thickness
        plt.axvline(position * 1000, color='r', linestyle='--', alpha=0.5)
    
    plt.tight_layout()
    plt.show()

elif choice == "2":
    print("\n" + "=" * 70)
    print("FIN DESIGN AND SIZING")
    print("=" * 70)
    
    print("\nFin Geometry:")
    L = float(input("  Length (mm) [default: 50]: ") or "50") / 1000
    t = float(input("  Thickness (mm) [default: 2]: ") or "2") / 1000
    w = float(input("  Width (mm) [default: 10]: ") or "10") / 1000
    
    print("\nMaterial:")
    print("  1. Aluminum (k=237 W/m·K)")
    print("  2. Copper (k=401 W/m·K)")
    print("  3. Steel (k=50 W/m·K)")
    print("  4. Custom")
    mat_choice = input("Choice [default: 1]: ").strip() or "1"
    
    if mat_choice == "1":
        k = 237
    elif mat_choice == "2":
        k = 401
    elif mat_choice == "3":
        k = 50
    else:
        k = float(input("Enter k (W/m·K): "))
    
    print("\nOperating Conditions:")
    T_base = float(input("  Base temperature (°C) [default: 100]: ") or "100")
    T_ambient = float(input("  Ambient temperature (°C) [default: 25]: ") or "25")
    
    print("\nConvection:")
    print("  1. Free air (~5 W/m²·K)")
    print("  2. Forced air low (~25 W/m²·K)")
    print("  3. Forced air high (~100 W/m²·K)")
    print("  4. Custom")
    h_choice = input("Choice [default: 2]: ").strip() or "2"
    
    if h_choice == "1":
        h = 5
    elif h_choice == "2":
        h = 25
    elif h_choice == "3":
        h = 100
    else:
        h = float(input("Enter h (W/m²·K): "))
    
    # Create and analyze fin
    fin = Fin(L, t, w, k, h, T_base, T_ambient)
    
    print("\n" + "=" * 70)
    print("CALCULATING...")
    print("=" * 70)
    
    fin.summary()
    
    # Plot temperature distribution
    print("\nGenerating temperature distribution plot...")
    x, T = fin.temperature_distribution()
    
    plt.figure(figsize=(10, 6))
    plt.plot(x * 1000, T, 'r-', linewidth=2)
    plt.axhline(T_ambient, color='b', linestyle='--', label='Ambient Temperature')
    plt.axhline(T_base, color='g', linestyle='--', label='Base Temperature')
    plt.xlabel('Distance from Base (mm)', fontsize=12)
    plt.ylabel('Temperature (°C)', fontsize=12)
    plt.title('Temperature Distribution Along Fin', fontsize=14, fontweight='bold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

else:
    print("Invalid choice")

print("\n" + "=" * 70)
print("Analysis Complete!")
print("=" * 70)
