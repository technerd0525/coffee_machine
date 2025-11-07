import json
import os
from abc import ABC, abstractmethod
from typing import Optional
from app.models import CoffeeMachineState


class StorageBackend(ABC):
    """Abstract base class for storage backends"""
    
    @abstractmethod
    def load(self) -> Optional[CoffeeMachineState]:
        """Load state from storage"""
        pass
    
    @abstractmethod
    def save(self, state: CoffeeMachineState):
        """Save state to storage"""
        pass


class InMemoryStorage(StorageBackend):
    """In-memory storage backend (state is lost on restart)"""
    
    def __init__(self):
        self._state: Optional[CoffeeMachineState] = None
    
    def load(self) -> Optional[CoffeeMachineState]:
        if self._state is None:
            # Initialize with default values
            self._state = CoffeeMachineState()
        return self._state
    
    def save(self, state: CoffeeMachineState):
        self._state = state


class FileStorage(StorageBackend):
    """File-based storage backend (persists to JSON file)"""
    
    def __init__(self, file_path: str = None):
        from app.config import settings
        self.file_path = file_path or settings.STATE_FILE_PATH
    
    def load(self) -> Optional[CoffeeMachineState]:
        if not os.path.exists(self.file_path):
            # Return default state if file doesn't exist
            return CoffeeMachineState()
        
        try:
            with open(self.file_path, 'r') as f:
                data = json.load(f)
                return CoffeeMachineState(**data)
        except (json.JSONDecodeError, KeyError, ValueError) as e:
            # If file is corrupted, return default state
            print(f"Warning: Could not load state from file: {e}. Using default state.")
            return CoffeeMachineState()
    
    def save(self, state: CoffeeMachineState):
        try:
            with open(self.file_path, 'w') as f:
                json.dump(state.dict(), f, indent=2)
        except IOError as e:
            raise RuntimeError(f"Failed to save state to file: {e}")


class StorageManager:
    """Manages storage backends and provides a unified interface"""
    
    def __init__(self, storage_type: str = None):
        """
        Initialize storage manager
        
        Args:
            storage_type: "memory" for in-memory storage, "file" for file-based storage
        """
        from app.config import settings
        storage_type = storage_type or settings.STORAGE_TYPE
        
        if storage_type == "memory":
            self.backend: StorageBackend = InMemoryStorage()
        elif storage_type == "file":
            self.backend: StorageBackend = FileStorage()
        else:
            raise ValueError(f"Unknown storage type: {storage_type}. Use 'memory' or 'file'")
    
    def load_state(self) -> CoffeeMachineState:
        """Load state from the configured storage backend"""
        state = self.backend.load()
        if state is None:
            state = CoffeeMachineState()
        return state
    
    def save_state(self, state: CoffeeMachineState):
        """Save state to the configured storage backend"""
        self.backend.save(state)

