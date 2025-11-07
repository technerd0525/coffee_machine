import pytest
import os
import tempfile
from app.storage import StorageManager, InMemoryStorage, FileStorage
from app.models import CoffeeMachineState


class TestInMemoryStorage:
    """Test cases for in-memory storage"""
    
    def test_load_default_state(self):
        """Test loading default state when no state exists"""
        storage = InMemoryStorage()
        state = storage.load()
        
        assert state is not None
        assert state.water_level_ml == 2000.0
        assert state.coffee_level_g == 500.0
    
    def test_save_and_load(self):
        """Test saving and loading state"""
        storage = InMemoryStorage()
        
        # Save a custom state
        custom_state = CoffeeMachineState(
            water_level_ml=1000.0,
            coffee_level_g=250.0
        )
        storage.save(custom_state)
        
        # Load and verify
        loaded_state = storage.load()
        assert loaded_state.water_level_ml == 1000.0
        assert loaded_state.coffee_level_g == 250.0


class TestFileStorage:
    """Test cases for file-based storage"""
    
    def test_load_default_state_when_file_not_exists(self):
        """Test loading default state when file doesn't exist"""
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = os.path.join(tmpdir, "test_state.json")
            storage = FileStorage(file_path)
            state = storage.load()
            
            assert state is not None
            assert state.water_level_ml == 2000.0
            assert state.coffee_level_g == 500.0
    
    def test_save_and_load(self):
        """Test saving and loading state from file"""
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = os.path.join(tmpdir, "test_state.json")
            storage = FileStorage(file_path)
            
            # Save a custom state
            custom_state = CoffeeMachineState(
                water_level_ml=1500.0,
                coffee_level_g=300.0
            )
            storage.save(custom_state)
            
            # Verify file exists
            assert os.path.exists(file_path)
            
            # Load and verify
            loaded_state = storage.load()
            assert loaded_state.water_level_ml == 1500.0
            assert loaded_state.coffee_level_g == 300.0


class TestStorageManager:
    """Test cases for storage manager"""
    
    def test_memory_storage_manager(self):
        """Test storage manager with memory backend"""
        manager = StorageManager(storage_type="memory")
        
        state = manager.load_state()
        assert state.water_level_ml == 2000.0
        
        # Modify and save
        state.water_level_ml = 1000.0
        manager.save_state(state)
        
        # Load and verify
        loaded_state = manager.load_state()
        assert loaded_state.water_level_ml == 1000.0
    
    def test_file_storage_manager(self):
        """Test storage manager with file backend"""
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = os.path.join(tmpdir, "state.json")
            # We can't directly set file path, but we can test the manager
            manager = StorageManager(storage_type="file")
            
            state = manager.load_state()
            assert state is not None
            
            # Modify and save
            state.water_level_ml = 1500.0
            manager.save_state(state)
            
            # Load and verify
            loaded_state = manager.load_state()
            assert loaded_state.water_level_ml == 1500.0
    
    def test_invalid_storage_type(self):
        """Test that invalid storage type raises error"""
        with pytest.raises(ValueError):
            StorageManager(storage_type="invalid")

