"""Custom exceptions for the coffee machine application"""


class CoffeeMachineException(Exception):
    """Base exception for coffee machine errors"""
    pass


class InsufficientResourcesError(CoffeeMachineException):
    """Raised when there are insufficient resources to make coffee"""
    def __init__(self, message: str, coffee_needed: float = None, water_needed: float = None,
                 coffee_available: float = None, water_available: float = None):
        super().__init__(message)
        self.coffee_needed = coffee_needed
        self.water_needed = water_needed
        self.coffee_available = coffee_available
        self.water_available = water_available


class ContainerOverflowError(CoffeeMachineException):
    """Raised when attempting to fill a container beyond its capacity"""
    def __init__(self, message: str, container_type: str, current_level: float,
                 capacity: float, attempted_amount: float):
        super().__init__(message)
        self.container_type = container_type
        self.current_level = current_level
        self.capacity = capacity
        self.attempted_amount = attempted_amount


class StorageError(CoffeeMachineException):
    """Raised when there's an error with storage operations"""
    pass

