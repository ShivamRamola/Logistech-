"""
Package class for representing inventory items
"""


class Package:
    """Represents a package/item in the warehouse"""
    
    def __init__(self, tracking_id: str, size: float, destination: str, is_fragile: bool = False):
        self.tracking_id = tracking_id
        self.size = size
        self.destination = destination
        self.is_fragile = is_fragile
        self.bin_id = None  # Assigned bin ID
        self.truck_id = None  # Assigned truck ID
        self.status = "pending"  # pending, stored, loaded, shipped
    
    def __repr__(self):
        return f"Package(tracking_id={self.tracking_id}, size={self.size}, destination={self.destination}, fragile={self.is_fragile})"
    
    def __eq__(self, other):
        """Equality based on tracking_id"""
        if not isinstance(other, Package):
            return NotImplemented
        return self.tracking_id == other.tracking_id
    
    def __hash__(self):
        """Make Package hashable for use in sets"""
        return hash(self.tracking_id)

