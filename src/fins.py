"""
Fin heat transfer analysis and efficiency calculations.
"""
import numpy as np

def fin_efficiency(m, L, shape='rectangular'):
    """
    Calculate fin efficiency
    
    Args:
        m: Fin parameter sqrt(hP/kA) where h=convection coeff, P=perimeter, 
           k=thermal conductivity, A=cross-sectional area (1/m)
        L: Fin length (m)
        shape: 'rectangular', 'triangular', or 'parabolic'
    
    Returns:
        eta: Fin efficiency (0-1)
    """
    mL = m * L
    
    if shape == 'rectangular':
        # Rectangular fin with adiabatic tip
        if mL < 0.01:
            return 1.0
        eta = np.tanh(mL) / mL
    
    elif shape == 'triangular':
        # Triangular fin
        from scipy.special import iv  # Modified Bessel function
        eta = iv(1, 2*mL) / (mL * iv(0, 2*mL))
    
    elif shape == 'parabolic':
        # Parabolic fin (approximate)
        C = 2 * mL
        eta = 2 / (C * (1 + C**0.5))
    
    else:
        raise ValueError(f"Unknown fin shape: {shape}")
    
    return eta

class Fin:
    """General fin analysis"""
    
    def __init__(self, length, thickness, width, thermal_conductivity, 
                 convection_coefficient, T_base, T_ambient, shape='rectangular'):
        """
        Args:
            length: Fin length L (m)
            thickness: Fin thickness t (m)
            width: Fin width w (m)
            thermal_conductivity: k (W/m·K)
            convection_coefficient: h (W/m²·K)
            T_base: Base temperature (°C)
            T_ambient: Ambient fluid temperature (°C)
            shape: 'rectangular', 'triangular', or 'parabolic'
        """
        self.L = length
        self.t = thickness
        self.w = width
        self.k = thermal_conductivity
        self.h = convection_coefficient
        self.T_base = T_base
        self.T_ambient = T_ambient
        self.shape = shape
        
        # Calculate geometric parameters
        self.A_c = thickness * width  # Cross-sectional area
        self.P = 2 * (thickness + width)  # Perimeter
        
        # Fin parameter
        self.m = np.sqrt(self.h * self.P / (self.k * self.A_c))
    
    def efficiency(self):
        """Calculate fin efficiency"""
        return fin_efficiency(self.m, self.L, self.shape)
    
    def heat_transfer(self):
        """
        Calculate actual heat transfer from fin
        
        Returns:
            q_fin: Heat transfer rate (W)
        """
        eta = self.efficiency()
        
        # Maximum possible heat transfer (if entire fin at base temp)
        A_fin = self.P * self.L  # Surface area
        q_max = self.h * A_fin * (self.T_base - self.T_ambient)
        
        # Actual heat transfer
        q_fin = eta * q_max
        
        return q_fin
    
    def temperature_distribution(self, num_points=100):
        """
        Calculate temperature along fin length
        
        Returns:
            x: Position array (m)
            T: Temperature array (°C)
        """
        x = np.linspace(0, self.L, num_points)
        theta_b = self.T_base - self.T_ambient
        
        if self.shape == 'rectangular':
            # Theta(x) = theta_b * cosh(m(L-x)) / cosh(mL)
            theta = theta_b * np.cosh(self.m * (self.L - x)) / np.cosh(self.m * self.L)
        else:
            # Approximate for other shapes
            theta = theta_b * np.exp(-self.m * x)
        
        T = self.T_ambient + theta
        
        return x, T
    
    def summary(self):
        """Print fin analysis summary"""
        print("=" * 60)
        print("FIN HEAT TRANSFER ANALYSIS")
        print("=" * 60)
        
        print(f"\nGeometry:")
        print(f"  Shape: {self.shape}")
        print(f"  Length: {self.L*1000:.1f} mm")
        print(f"  Thickness: {self.t*1000:.2f} mm")
        print(f"  Width: {self.w*1000:.1f} mm")
        print(f"  Cross-sectional area: {self.A_c*1e6:.2f} mm²")
        
        print(f"\nMaterial & Conditions:")
        print(f"  Thermal conductivity: {self.k:.1f} W/m·K")
        print(f"  Convection coefficient: {self.h:.1f} W/m²·K")
        print(f"  Base temperature: {self.T_base:.1f}°C")
        print(f"  Ambient temperature: {self.T_ambient:.1f}°C")
        
        eta = self.efficiency()
        q = self.heat_transfer()
        
        print(f"\nResults:")
        print(f"  Fin parameter (m): {self.m:.2f} 1/m")
        print(f"  Fin efficiency: {eta*100:.1f}%")
        print(f"  Heat transfer rate: {q:.2f} W")
        
        # Tip temperature
        x_tip, T_tip_array = self.temperature_distribution(2)
        T_tip = T_tip_array[-1]
        print(f"  Tip temperature: {T_tip:.1f}°C")
        
        print("=" * 60)
