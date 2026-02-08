"""
Convection boundary condition utilities and correlations.
"""
import numpy as np

class ConvectionBoundary:
    """Convection boundary condition handler"""
    
    def __init__(self, h, T_fluid, name="Surface"):
        """
        Args:
            h: Convection heat transfer coefficient (W/m²·K)
            T_fluid: Fluid temperature (°C)
            name: Boundary identifier
        """
        self.h = h
        self.T_fluid = T_fluid
        self.name = name
    
    def heat_flux(self, T_surface):
        """Calculate heat flux from surface to fluid"""
        return self.h * (T_surface - self.T_fluid)
    
    def __repr__(self):
        return f"{self.name}: h={self.h} W/m²·K, T_fluid={self.T_fluid}°C"

# Common convection coefficients (W/m²·K)
CONVECTION_COEFFICIENTS = {
    'free_air': 5,           # Free convection in air
    'forced_air_low': 25,    # Low-velocity forced air
    'forced_air_high': 100,  # High-velocity forced air
    'free_water': 500,       # Free convection in water
    'forced_water': 3000,    # Forced convection in water
    'steam': 10000,          # Condensing steam
    'boiling_water': 5000    # Boiling water
}

def estimate_h(flow_type):
    """
    Estimate convection coefficient for common situations
    
    Args:
        flow_type: String key from CONVECTION_COEFFICIENTS
    
    Returns:
        h: Estimated convection coefficient (W/m²·K)
    """
    if flow_type not in CONVECTION_COEFFICIENTS:
        available = ", ".join(CONVECTION_COEFFICIENTS.keys())
        raise ValueError(f"Unknown flow type. Available: {available}")
    
    return CONVECTION_COEFFICIENTS[flow_type]
