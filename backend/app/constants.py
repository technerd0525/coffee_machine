"""Constants for coffee machine recipes and configuration"""


class CoffeeRecipes:
    """Coffee recipe constants (coffee in grams, water in milliliters)"""
    ESPRESSO_COFFEE = 8.0
    ESPRESSO_WATER = 24.0
    
    DOUBLE_ESPRESSO_COFFEE = 16.0
    DOUBLE_ESPRESSO_WATER = 48.0
    
    AMERICANO_COFFEE = 16.0
    AMERICANO_WATER = 148.0
    
    RISTRETTO_COFFEE = 8.0
    RISTRETTO_WATER = 16.0


class CoffeeTypes:
    """Coffee type identifiers"""
    ESPRESSO = "espresso"
    DOUBLE_ESPRESSO = "double-espresso"
    AMERICANO = "americano"
    RISTRETTO = "ristretto"


class ContainerTypes:
    """Container type identifiers"""
    WATER = "water"
    COFFEE = "coffee"

