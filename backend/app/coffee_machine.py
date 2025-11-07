from typing import Tuple
from app.models import CoffeeMachineState
from app.storage import StorageManager
from app.constants import CoffeeRecipes
from app.exceptions import InsufficientResourcesError, ContainerOverflowError


class CoffeeMachine:
    """Main coffee machine logic"""
    
    # Coffee recipes (coffee in grams, water in milliliters)
    ESPRESSO_COFFEE = CoffeeRecipes.ESPRESSO_COFFEE
    ESPRESSO_WATER = CoffeeRecipes.ESPRESSO_WATER
    
    DOUBLE_ESPRESSO_COFFEE = CoffeeRecipes.DOUBLE_ESPRESSO_COFFEE
    DOUBLE_ESPRESSO_WATER = CoffeeRecipes.DOUBLE_ESPRESSO_WATER
    
    AMERICANO_COFFEE = CoffeeRecipes.AMERICANO_COFFEE
    AMERICANO_WATER = CoffeeRecipes.AMERICANO_WATER
    
    def __init__(self, storage_manager: StorageManager):
        self.storage = storage_manager
    
    def _get_state(self) -> CoffeeMachineState:
        """Get current state from storage"""
        return self.storage.load_state()
    
    def _save_state(self, state: CoffeeMachineState):
        """Save state to storage"""
        self.storage.save_state(state)
    
    def _check_resources(self, coffee_needed: float, water_needed: float) -> None:
        """Check if there are enough resources to make coffee. Raises InsufficientResourcesError if not."""
        state = self._get_state()
        issues = []
        
        if state.coffee_level_g < coffee_needed:
            issues.append(f"coffee container is empty (need {coffee_needed}g, have {state.coffee_level_g:.1f}g)")
        
        if state.water_level_ml < water_needed:
            issues.append(f"water container is empty (need {water_needed}ml, have {state.water_level_ml:.1f}ml)")
        
        if issues:
            error_msg = "Cannot make coffee: " + " and ".join(issues)
            raise InsufficientResourcesError(
                error_msg,
                coffee_needed=coffee_needed,
                water_needed=water_needed,
                coffee_available=state.coffee_level_g,
                water_available=state.water_level_ml
            )
    
    def _make_coffee(self, coffee_needed: float, water_needed: float, coffee_type: str) -> dict:
        """Internal method to make coffee"""
        self._check_resources(coffee_needed, water_needed)
        
        state = self._get_state()
        state.coffee_level_g -= coffee_needed
        state.water_level_ml -= water_needed
        
        # Ensure levels don't go negative (safety check)
        state.coffee_level_g = max(0, state.coffee_level_g)
        state.water_level_ml = max(0, state.water_level_ml)
        
        self._save_state(state)
        
        return {
            "message": f"Successfully made {coffee_type}! Used {coffee_needed}g coffee and {water_needed}ml water.",
            "water_remaining_ml": state.water_level_ml,
            "coffee_remaining_g": state.coffee_level_g
        }
    
    def make_espresso(self) -> dict:
        """Make a single espresso"""
        return self._make_coffee(
            self.ESPRESSO_COFFEE,
            self.ESPRESSO_WATER,
            "Espresso"
        )
    
    def make_double_espresso(self) -> dict:
        """Make a double espresso"""
        return self._make_coffee(
            self.DOUBLE_ESPRESSO_COFFEE,
            self.DOUBLE_ESPRESSO_WATER,
            "Double Espresso"
        )
    
    def make_americano(self) -> dict:
        """Make an americano"""
        return self._make_coffee(
            self.AMERICANO_COFFEE,
            self.AMERICANO_WATER,
            "Americano"
        )
    
    def fill_water(self, amount_ml: float) -> dict:
        """Fill the water container"""
        state = self._get_state()
        
        new_level = state.water_level_ml + amount_ml
        
        if new_level > state.water_capacity_ml:
            overflow = new_level - state.water_capacity_ml
            raise ContainerOverflowError(
                f"Cannot fill water container: adding {amount_ml}ml would cause overflow. "
                f"Current level: {state.water_level_ml:.1f}ml, capacity: {state.water_capacity_ml:.1f}ml. "
                f"Overflow would be: {overflow:.1f}ml",
                container_type="water",
                current_level=state.water_level_ml,
                capacity=state.water_capacity_ml,
                attempted_amount=amount_ml
            )
        
        state.water_level_ml = new_level
        self._save_state(state)
        
        return {
            "water_level_ml": state.water_level_ml,
            "coffee_level_g": state.coffee_level_g,
            "water_capacity_ml": state.water_capacity_ml,
            "coffee_capacity_g": state.coffee_capacity_g,
            "message": f"Successfully filled {amount_ml}ml of water. New level: {state.water_level_ml:.1f}ml"
        }
    
    def fill_coffee(self, amount_g: float) -> dict:
        """Fill the coffee container"""
        state = self._get_state()
        
        new_level = state.coffee_level_g + amount_g
        
        if new_level > state.coffee_capacity_g:
            overflow = new_level - state.coffee_capacity_g
            raise ContainerOverflowError(
                f"Cannot fill coffee container: adding {amount_g}g would cause overflow. "
                f"Current level: {state.coffee_level_g:.1f}g, capacity: {state.coffee_capacity_g:.1f}g. "
                f"Overflow would be: {overflow:.1f}g",
                container_type="coffee",
                current_level=state.coffee_level_g,
                capacity=state.coffee_capacity_g,
                attempted_amount=amount_g
            )
        
        state.coffee_level_g = new_level
        self._save_state(state)
        
        return {
            "water_level_ml": state.water_level_ml,
            "coffee_level_g": state.coffee_level_g,
            "water_capacity_ml": state.water_capacity_ml,
            "coffee_capacity_g": state.coffee_capacity_g,
            "message": f"Successfully filled {amount_g}g of coffee. New level: {state.coffee_level_g:.1f}g"
        }

