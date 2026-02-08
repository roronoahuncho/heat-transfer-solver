"""
1D Heat Transfer & Fin Solver Library
"""
__version__ = '1.0.0'

from src.walls import CompositeWall
from src.fins import Fin, fin_efficiency
from src.convection import ConvectionBoundary

__all__ = ['CompositeWall', 'Fin', 'fin_efficiency', 'ConvectionBoundary']
