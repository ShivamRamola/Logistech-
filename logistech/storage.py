"""
Storage Unit Classes: Abstract base class and concrete implementations
"""
from abc import ABC, abstractmethod


class StorageUnit(ABC):
    """Abstract base class for storage units (Bins and Trucks)"""
    
    def __init__(self, capacity: float):
        self.capacity = capacity
        self.occupied_space = 0.0
    
    @abstractmethod
    def occupy_space(self, amount: float) -> bool:
        """
        Attempt to occupy space in this storage unit.
        
        Args:
            amount: The amount of space to occupy
            
        Returns:
            True if space was successfully occupied, False otherwise
        """
        pass
    
    def free_space(self) -> float:
        """
        Calculate the remaining free space in this storage unit.
        
        Returns:
            The amount of free space remaining
        """
        return max(0.0, self.capacity - self.occupied_space)
    
    def is_full(self) -> bool:
        """Check if the storage unit is full"""
        return self.free_space() <= 0.0


class StorageBin(StorageUnit):
    """Concrete implementation of a storage bin"""
    
    def __init__(self, bin_id: int, capacity: float, location_code: str):
        super().__init__(capacity)
        self.bin_id = bin_id
        self.location_code = location_code
        self.packages = []  # Track packages stored in this bin
    
    def occupy_space(self, amount: float) -> bool:
        """
        Attempt to occupy space in this bin.
        
        Args:
            amount: The amount of space to occupy
            
        Returns:
            True if space was successfully occupied, False otherwise
        """
        if self.free_space() >= amount:
            self.occupied_space += amount
            return True
        return False
    
    def __lt__(self, other):
        """Comparison operator for sorting bins by capacity (required for binary search)"""
        if not isinstance(other, StorageBin):
            return NotImplemented
        return self.capacity < other.capacity
    
    def __eq__(self, other):
        """Equality operator"""
        if not isinstance(other, StorageBin):
            return NotImplemented
        return self.bin_id == other.bin_id
    
    def __repr__(self):
        return f"StorageBin(id={self.bin_id}, capacity={self.capacity}, location={self.location_code}, free={self.free_space():.2f})"


class DeliveryTruck(StorageUnit):
    """Concrete implementation of a delivery truck"""
    
    def __init__(self, truck_id: str, capacity: float, destination: str):
        super().__init__(capacity)
        self.truck_id = truck_id
        self.destination = destination
        self.packages = []  # Track packages loaded in this truck
    
    def occupy_space(self, amount: float) -> bool:
        """
        Attempt to occupy space in this truck.
        
        Args:
            amount: The amount of space to occupy
            
        Returns:
            True if space was successfully occupied, False otherwise
        """
        if self.free_space() >= amount:
            self.occupied_space += amount
            return True
        return False
    
    def __repr__(self):
        return f"DeliveryTruck(id={self.truck_id}, capacity={self.capacity}, destination={self.destination}, free={self.free_space():.2f})"

