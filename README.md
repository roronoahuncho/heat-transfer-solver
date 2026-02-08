# 1D Heat Transfer & Fin Solver Library

A professional heat transfer analysis library for steady-state 1D conduction through composite walls and fin heat transfer calculations.

## Features

- **Composite Wall Solver**: Multi-layer heat transfer with convection boundaries
- **Fin Analysis**: Efficiency calculations and temperature distributions
- **Convection Boundaries**: Common heat transfer coefficients and custom values
- **Temperature Profiles**: Visualization of temperature distribution
- **Interactive Design Tool**: User-friendly interface for sizing and analysis
- **Validation Examples**: Industry-standard test cases

## Installation
```bash
chmod +x setup.sh
./setup.sh
```

## Quick Start

### Interactive Mode
```bash
source venv/bin/activate
python interactive_solver.py
```

Choose between:
1. **Composite Wall Analysis** - Design building walls, insulation systems
2. **Fin Design** - Size cooling fins, heat sinks

### Example: Composite Wall
```python
from src.walls import CompositeWall

# Create wall
wall = CompositeWall()
wall.add_layer(0.01, 0.8, "Drywall")        # 10mm, k=0.8 W/m·K
wall.add_layer(0.15, 0.04, "Insulation")    # 150mm, k=0.04 W/m·K
wall.add_layer(0.1, 1.0, "Concrete")        # 100mm, k=1.0 W/m·K

# Boundary conditions
wall.set_inner_convection(h=10, T_fluid=20)   # Inside: 20°C
wall.set_outer_convection(h=25, T_fluid=-10)  # Outside: -10°C

# Calculate
q = wall.calculate_heat_flux()  # Heat flux in W/m²
print(f"Heat loss: {q:.2f} W/m²")
```

### Example: Fin Analysis
```python
from src.fins import Fin

# Aluminum fin in forced air
fin = Fin(
    length=0.05,           # 50mm
    thickness=0.002,       # 2mm
    width=0.01,            # 10mm
    thermal_conductivity=237,  # Aluminum
    convection_coefficient=25,  # Forced air
    T_base=100,            # 100°C base
    T_ambient=25           # 25°C ambient
)

eta = fin.efficiency()
q = fin.heat_transfer()
print(f"Efficiency: {eta*100:.1f}%")
print(f"Heat transfer: {q:.2f} W")
```

## Applications

### Building Design
- Calculate heat loss through walls
- Size insulation thickness
- Optimize thermal resistance
- Meet energy code requirements

### Electronics Cooling
- Design heat sinks
- Size cooling fins
- Optimize fin geometry
- Calculate thermal performance

### HVAC Systems
- Analyze heat exchangers
- Size ductwork insulation
- Calculate pipe heat loss
- Design thermal barriers

### Industrial Equipment
- Furnace wall design
- Boiler insulation
- Cold storage walls
- Process equipment thermal analysis

## Theory

### Composite Walls

Steady-state 1D conduction with thermal resistance network:
```
q = ΔT / R_total

where R_total = R_conv,i + Σ(L/k) + R_conv,o
```

### Fin Efficiency

For rectangular fins with adiabatic tip:
```
η = tanh(mL) / (mL)

where m = √(hP/kA)
```

## Validation

Library validated against:
- Incropera & DeWitt heat transfer textbook examples
- ASHRAE Handbook fundamentals
- Industry-standard wall assemblies (R-values)

## Common Materials

**Thermal Conductivity (W/m·K):**
- Aluminum: 237
- Copper: 401
- Steel: 50
- Concrete: 0.8-1.4
- Fiberglass insulation: 0.04
- Polystyrene foam: 0.03

**Convection Coefficients (W/m²·K):**
- Free air: ~5
- Forced air (low): ~25
- Forced air (high): ~100
- Free water: ~500
- Forced water: ~3000

## Output Examples

- Temperature vs position plots
- Interface temperature calculations
- Heat flux values
- Thermal resistance breakdown
- Fin efficiency curves

## Use Cases

**When to use this library:**
- Sizing insulation for energy efficiency
- Designing cooling systems
- Analyzing thermal bridges
- Optimizing fin geometry
- Educational heat transfer problems

## License

MIT
