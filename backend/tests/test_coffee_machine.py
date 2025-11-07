import pytest
from app.coffee_machine import CoffeeMachine
from app.storage import StorageManager, InMemoryStorage
from app.models import CoffeeMachineState
from app.exceptions import InsufficientResourcesError, ContainerOverflowError


@pytest.fixture
def storage_manager():
    """Create a storage manager with in-memory storage for testing"""
    manager = StorageManager(storage_type="memory")
    return manager


@pytest.fixture
def coffee_machine(storage_manager):
    """Create a coffee machine instance for testing"""
    return CoffeeMachine(storage_manager)


@pytest.fixture
def empty_machine(storage_manager):
    """Create a coffee machine with empty containers"""
    machine = CoffeeMachine(storage_manager)
    state = CoffeeMachineState(water_level_ml=0, coffee_level_g=0)
    storage_manager.save_state(state)
    return machine


class TestCoffeeMachine:
    """Test cases for coffee machine functionality"""
    
    def test_make_espresso_success(self, coffee_machine):
        """Test making an espresso with sufficient resources"""
        result = coffee_machine.make_espresso()
        
        assert result["message"].startswith("Successfully made Espresso")
        assert result["water_remaining_ml"] == pytest.approx(1976.0, abs=0.1)
        assert result["coffee_remaining_g"] == pytest.approx(492.0, abs=0.1)
    
    def test_make_double_espresso_success(self, coffee_machine):
        """Test making a double espresso with sufficient resources"""
        result = coffee_machine.make_double_espresso()
        
        assert result["message"].startswith("Successfully made Double Espresso")
        assert result["water_remaining_ml"] == pytest.approx(1952.0, abs=0.1)
        assert result["coffee_remaining_g"] == pytest.approx(484.0, abs=0.1)
    
    def test_make_americano_success(self, coffee_machine):
        """Test making an americano with sufficient resources"""
        result = coffee_machine.make_americano()
        
        assert result["message"].startswith("Successfully made Americano")
        assert result["water_remaining_ml"] == pytest.approx(1852.0, abs=0.1)
        assert result["coffee_remaining_g"] == pytest.approx(484.0, abs=0.1)
    
    def test_make_espresso_insufficient_coffee(self, empty_machine):
        """Test making espresso with insufficient coffee"""
        # Add only water
        empty_machine.fill_water(100)
        
        with pytest.raises(InsufficientResourcesError) as exc_info:
            empty_machine.make_espresso()
        
        assert "coffee container is empty" in str(exc_info.value).lower()
    
    def test_make_espresso_insufficient_water(self, empty_machine):
        """Test making espresso with insufficient water"""
        # Add only coffee
        empty_machine.fill_coffee(100)
        
        with pytest.raises(InsufficientResourcesError) as exc_info:
            empty_machine.make_espresso()
        
        assert "water container is empty" in str(exc_info.value).lower()
    
    def test_make_espresso_both_empty(self, empty_machine):
        """Test making espresso with both containers empty"""
        with pytest.raises(InsufficientResourcesError) as exc_info:
            empty_machine.make_espresso()
        
        error_msg = str(exc_info.value).lower()
        assert "coffee container is empty" in error_msg or "water container is empty" in error_msg
    
    def test_fill_water_success(self, coffee_machine):
        """Test filling water container successfully"""
        # First use some water to make room (container starts at capacity)
        initial_state = coffee_machine._get_state()
        coffee_machine._make_coffee(8.0, 24.0, "Test")
        
        # Get state after using water
        state_after_use = coffee_machine._get_state()
        available_space = state_after_use.water_capacity_ml - state_after_use.water_level_ml
        
        # Fill with an amount that fits in available space
        # Use a reasonable amount that's less than available space
        fill_amount = min(10.0, available_space * 0.5) if available_space > 0 else 0.1
        result = coffee_machine.fill_water(fill_amount)
        
        # Should be able to fill successfully
        assert result["water_level_ml"] <= initial_state.water_capacity_ml
        assert result["water_level_ml"] >= state_after_use.water_level_ml
        assert "Successfully filled" in result["message"]
    
    def test_fill_water_overflow(self, coffee_machine):
        """Test filling water container causing overflow"""
        # Try to fill more than capacity
        with pytest.raises(ContainerOverflowError) as exc_info:
            coffee_machine.fill_water(5000)
        
        assert "overflow" in str(exc_info.value).lower()
    
    def test_fill_coffee_success(self, coffee_machine):
        """Test filling coffee container successfully"""
        # First use some coffee to make room (container starts at capacity)
        initial_state = coffee_machine._get_state()
        coffee_machine._make_coffee(8.0, 24.0, "Test")
        
        # Get state after using coffee
        state_after_use = coffee_machine._get_state()
        available_space = state_after_use.coffee_capacity_g - state_after_use.coffee_level_g
        
        # Fill with an amount that fits in available space
        # Use a reasonable amount that's less than available space
        fill_amount = min(5.0, available_space * 0.5) if available_space > 0 else 0.1
        result = coffee_machine.fill_coffee(fill_amount)
        
        # Should be able to fill successfully
        assert result["coffee_level_g"] <= initial_state.coffee_capacity_g
        assert result["coffee_level_g"] >= state_after_use.coffee_level_g
        assert "Successfully filled" in result["message"]
    
    def test_fill_coffee_overflow(self, coffee_machine):
        """Test filling coffee container causing overflow"""
        # Try to fill more than capacity
        with pytest.raises(ContainerOverflowError) as exc_info:
            coffee_machine.fill_coffee(1000)
        
        assert "overflow" in str(exc_info.value).lower()
    
    def test_multiple_coffees_consume_resources(self, coffee_machine):
        """Test that making multiple coffees correctly consumes resources"""
        initial_state = coffee_machine._get_state()
        initial_water = initial_state.water_level_ml
        initial_coffee = initial_state.coffee_level_g
        
        # Make 5 espressos
        for _ in range(5):
            coffee_machine.make_espresso()
        
        final_state = coffee_machine._get_state()
        
        expected_water = initial_water - (5 * 24.0)
        expected_coffee = initial_coffee - (5 * 8.0)
        
        assert final_state.water_level_ml == pytest.approx(expected_water, abs=0.1)
        assert final_state.coffee_level_g == pytest.approx(expected_coffee, abs=0.1)

