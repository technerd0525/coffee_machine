from pydantic import BaseModel, Field
from typing import Optional


def get_default_water_capacity():
    """Get default water capacity from config"""
    from app.config import settings
    return settings.DEFAULT_WATER_CAPACITY_ML


def get_default_coffee_capacity():
    """Get default coffee capacity from config"""
    from app.config import settings
    return settings.DEFAULT_COFFEE_CAPACITY_G


class CoffeeMachineState(BaseModel):
    """Internal state model for the coffee machine"""
    water_level_ml: float = Field(default_factory=get_default_water_capacity, description="Current water level in milliliters")
    coffee_level_g: float = Field(default_factory=get_default_coffee_capacity, description="Current coffee level in grams")
    water_capacity_ml: float = Field(default_factory=get_default_water_capacity, description="Water container capacity in milliliters")
    coffee_capacity_g: float = Field(default_factory=get_default_coffee_capacity, description="Coffee container capacity in grams")
    
    class Config:
        """Pydantic config"""
        json_encoders = {
            float: lambda v: round(v, 2) if v else v
        }


class CoffeeRequest(BaseModel):
    """Request model for making coffee (currently not used but available for future use)"""
    pass


class FillRequest(BaseModel):
    """Request model for filling containers"""
    amount: float = Field(gt=0, description="Amount to fill (ml for water, g for coffee)")


class StatusResponse(BaseModel):
    """Response model for status and fill operations"""
    water_level_ml: float
    coffee_level_g: float
    water_capacity_ml: float
    coffee_capacity_g: float
    message: str


class CoffeeResponse(BaseModel):
    """Response model for coffee making operations"""
    success: bool
    message: str
    water_remaining_ml: float
    coffee_remaining_g: float

