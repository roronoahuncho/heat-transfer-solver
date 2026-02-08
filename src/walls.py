"""
Composite wall heat transfer solver with multiple layers and boundary conditions.
"""
import numpy as np

class Layer:
    """Single layer in a composite wall"""
    
    def __init__(self, thickness, thermal_conductivity, name="Layer"):
        """
        Args:
            thickness: Layer thickness (m)
            thermal_conductivity: Thermal conductivity k (W/m·K)
            name: Layer identifier
        """
        self.thickness = thickness
        self.k = thermal_conductivity
        self.name = name
        self.thermal_resistance = thickness / thermal_conductivity
    
    def __repr__(self):
        return f"{self.name}: {self.thickness*1000:.1f}mm, k={self.k:.2f} W/m·K"

class CompositeWall:
    """Composite wall with multiple layers and convection boundaries"""
    
    def __init__(self):
        self.layers = []
        self.h_inner = None  # Inner convection coefficient (W/m²·K)
        self.h_outer = None  # Outer convection coefficient (W/m²·K)
        self.T_inner_fluid = None  # Inner fluid temperature (°C)
        self.T_outer_fluid = None  # Outer fluid temperature (°C)
    
    def add_layer(self, thickness, thermal_conductivity, name="Layer"):
        """Add a layer to the wall"""
        layer = Layer(thickness, thermal_conductivity, name)
        self.layers.append(layer)
        return layer
    
    def set_inner_convection(self, h, T_fluid):
        """Set inner surface convection boundary condition"""
        self.h_inner = h
        self.T_inner_fluid = T_fluid
    
    def set_outer_convection(self, h, T_fluid):
        """Set outer surface convection boundary condition"""
        self.h_outer = h
        self.T_outer_fluid = T_fluid
    
    def calculate_thermal_resistance(self):
        """Calculate total thermal resistance (K/W per m²)"""
        R_total = 0.0
        
        # Inner convection resistance
        if self.h_inner is not None and self.h_inner > 0:
            R_total += 1.0 / self.h_inner
        
        # Conduction resistance through layers
        for layer in self.layers:
            R_total += layer.thermal_resistance
        
        # Outer convection resistance
        if self.h_outer is not None and self.h_outer > 0:
            R_total += 1.0 / self.h_outer
        
        return R_total
    
    def calculate_heat_flux(self):
        """
        Calculate steady-state heat flux through the wall (W/m²)
        
        Returns:
            q: Heat flux (W/m²), positive = heat flowing from inner to outer
        """
        if self.T_inner_fluid is None or self.T_outer_fluid is None:
            raise ValueError("Must set both inner and outer fluid temperatures")
        
        R_total = self.calculate_thermal_resistance()
        delta_T = self.T_inner_fluid - self.T_outer_fluid
        q = delta_T / R_total
        
        return q
    
    def calculate_temperature_profile(self, num_points=100):
        """
        Calculate temperature distribution through the wall
        
        Returns:
            x: Position array (m)
            T: Temperature array (°C)
        """
        q = self.calculate_heat_flux()
        
        x = [0]
        T = [self.T_inner_fluid]
        
        # Inner convection
        if self.h_inner is not None and self.h_inner > 0:
            T_surface_inner = self.T_inner_fluid - q / self.h_inner
            T.append(T_surface_inner)
            x.append(0)
        
        # Through each layer
        position = 0
        current_temp = T[-1]
        
        for layer in self.layers:
            # Temperature drop across layer
            delta_T = q * layer.thermal_resistance
            
            # Points within this layer
            layer_x = np.linspace(0, layer.thickness, max(2, num_points // len(self.layers)))
            layer_T = current_temp - delta_T * (layer_x / layer.thickness)
            
            x.extend(position + layer_x[1:])
            T.extend(layer_T[1:])
            
            position += layer.thickness
            current_temp -= delta_T
        
        # Outer convection
        if self.h_outer is not None and self.h_outer > 0:
            x.append(position)
            T.append(self.T_outer_fluid)
        
        return np.array(x), np.array(T)
    
    def get_interface_temperatures(self):
        """Get temperatures at each layer interface"""
        q = self.calculate_heat_flux()
        
        interfaces = []
        current_temp = self.T_inner_fluid
        
        # Inner surface
        if self.h_inner is not None and self.h_inner > 0:
            current_temp = self.T_inner_fluid - q / self.h_inner
            interfaces.append(("Inner surface", current_temp))
        
        # Layer interfaces
        for i, layer in enumerate(self.layers):
            current_temp -= q * layer.thermal_resistance
            if i < len(self.layers) - 1:
                interfaces.append((f"{layer.name}-{self.layers[i+1].name} interface", current_temp))
        
        # Outer surface
        interfaces.append(("Outer surface", current_temp))
        
        return interfaces
    
    def summary(self):
        """Print wall summary"""
        print("=" * 60)
        print("COMPOSITE WALL ANALYSIS")
        print("=" * 60)
        
        print("\nLayers:")
        total_thickness = 0
        for i, layer in enumerate(self.layers, 1):
            print(f"  {i}. {layer}")
            total_thickness += layer.thickness
        print(f"\nTotal thickness: {total_thickness*1000:.1f} mm")
        
        print(f"\nBoundary Conditions:")
        print(f"  Inner: T = {self.T_inner_fluid}°C, h = {self.h_inner} W/m²·K")
        print(f"  Outer: T = {self.T_outer_fluid}°C, h = {self.h_outer} W/m²·K")
        
        R_total = self.calculate_thermal_resistance()
        q = self.calculate_heat_flux()
        
        print(f"\nResults:")
        print(f"  Total thermal resistance: {R_total:.4f} m²·K/W")
        print(f"  Heat flux: {q:.2f} W/m²")
        print(f"  Heat transfer rate (per m²): {q:.2f} W")
        
        print(f"\nInterface Temperatures:")
        for name, temp in self.get_interface_temperatures():
            print(f"  {name}: {temp:.2f}°C")
        
        print("=" * 60)
