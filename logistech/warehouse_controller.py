"""
Warehouse Controller: Singleton Pattern Implementation
The central "Control Tower" for warehouse operations
"""
from typing import List, Optional, Tuple
from logistech.storage import StorageBin, DeliveryTruck
from logistech.package import Package
from logistech.conveyor import ConveyorBelt
from logistech.loading_dock import LoadingDock
from logistech.algorithms import binary_search_best_fit, backtracking_cargo_loader
from logistech.database import WarehouseDatabase


class WarehouseController:
    """
    Singleton Warehouse Controller - The single source of truth for inventory space and truck schedules.
    Prevents conflicts where two systems might assign the same storage shelf to different items.
    """
    
    _instance = None
    _initialized = False
    
    def __new__(cls):
        """Singleton pattern: ensure only one instance exists"""
        if cls._instance is None:
            cls._instance = super(WarehouseController, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        """Initialize the warehouse controller (only once)"""
        if WarehouseController._initialized:
            return
        
        # Core data structures
        self.bin_inventory: List[StorageBin] = []  # Sorted list of bins
        self.conveyor_queue = ConveyorBelt()  # FIFO Queue
        self.loading_stack = LoadingDock()  # LIFO Stack
        self.db_connection = WarehouseDatabase()
        
        # Track active trucks
        self.active_trucks: dict[str, DeliveryTruck] = {}
        
        # Load bin configuration from database on startup
        self._load_bins_from_database()
        
        WarehouseController._initialized = True
    
    def _load_bins_from_database(self):
        """Load bin configuration from SQL database on startup"""
        try:
            bin_configs = self.db_connection.load_bin_configuration()
            for config in bin_configs:
                bin_obj = StorageBin(
                    bin_id=config['bin_id'],
                    capacity=config['capacity'],
                    location_code=config['location_code']
                )
                bin_obj.occupied_space = config.get('occupied_space', 0.0)
                self.bin_inventory.append(bin_obj)
            
            # Sort bins by capacity (required for binary search)
            self.bin_inventory.sort()
            
            print(f"Loaded {len(self.bin_inventory)} bins from database")
        except Exception as e:
            print(f"Error loading bins from database: {e}")
    
    def add_bin(self, bin_id: int, capacity: float, location_code: str):
        """
        Add a new storage bin to the inventory
        
        Args:
            bin_id: Unique bin identifier
            capacity: Bin capacity
            location_code: Physical location code
        """
        try:
            # Check if bin already exists
            if any(bin.bin_id == bin_id for bin in self.bin_inventory):
                raise ValueError(f"Bin {bin_id} already exists")
            
            bin_obj = StorageBin(bin_id, capacity, location_code)
            self.bin_inventory.append(bin_obj)
            self.bin_inventory.sort()  # Maintain sorted order for binary search
            
            # Persist to database
            self.db_connection.save_bin_configuration(bin_id, capacity, location_code)
            
        except Exception as e:
            print(f"Error adding bin: {e}")
            raise
    
    def receive_package(self, package: Package):
        """
        Receive a package and add it to the conveyor belt (FIFO)
        
        Args:
            package: The package to receive
        """
        try:
            self.conveyor_queue.enqueue(package)
            # Log the package receipt
            self.db_connection.log_shipment(
                tracking_id=package.tracking_id,
                status="pending",
                package_size=package.size,
                destination=package.destination
            )
        except Exception as e:
            print(f"Error receiving package {package.tracking_id}: {e}")
            raise
    
    def process_conveyor_belt(self) -> Optional[Package]:
        """
        Process the next package from the conveyor belt (FIFO)
        
        Returns:
            The processed package, or None if conveyor is empty
        """
        package = self.conveyor_queue.dequeue()
        if package:
            # Find best-fit bin using binary search
            bin_obj = binary_search_best_fit(self.bin_inventory, package.size)
            
            if bin_obj and bin_obj.occupy_space(package.size):
                package.bin_id = bin_obj.bin_id
                package.status = "stored"
                bin_obj.packages.append(package)
                
                # Update database
                try:
                    self.db_connection.log_shipment(
                        tracking_id=package.tracking_id,
                        status="stored",
                        bin_id=bin_obj.bin_id,
                        package_size=package.size,
                        destination=package.destination
                    )
                    self.db_connection.update_bin_occupancy(
                        bin_obj.bin_id,
                        bin_obj.occupied_space
                    )
                except Exception as e:
                    print(f"Error logging shipment to database: {e}")
                    # Rollback: free the space
                    bin_obj.occupied_space -= package.size
                    bin_obj.packages.remove(package)
                    package.bin_id = None
                    package.status = "pending"
                    raise
            else:
                # No suitable bin found
                package.status = "rejected"
                self.db_connection.log_shipment(
                    tracking_id=package.tracking_id,
                    status="rejected",
                    package_size=package.size,
                    destination=package.destination
                )
        
        return package
    
    def create_truck(self, truck_id: str, capacity: float, destination: str) -> DeliveryTruck:
        """
        Create a new delivery truck
        
        Args:
            truck_id: Unique truck identifier
            capacity: Truck capacity
            destination: Delivery destination
            
        Returns:
            The created DeliveryTruck object
        """
        truck = DeliveryTruck(truck_id, capacity, destination)
        self.active_trucks[truck_id] = truck
        return truck
    
    def load_package_to_truck(self, package: Package, truck_id: str) -> bool:
        """
        Load a package onto a truck using the loading dock (LIFO)
        
        Args:
            package: The package to load
            truck_id: Target truck identifier
            
        Returns:
            True if package was successfully loaded, False otherwise
        """
        try:
            if truck_id not in self.active_trucks:
                raise ValueError(f"Truck {truck_id} not found")
            
            truck = self.active_trucks[truck_id]
            
            if truck.occupy_space(package.size):
                # Load onto stack (LIFO)
                self.loading_stack.push(package)
                package.truck_id = truck_id
                package.status = "loaded"
                truck.packages.append(package)
                
                # Log to database
                self.db_connection.log_shipment(
                    tracking_id=package.tracking_id,
                    status="loaded",
                    truck_id=truck_id,
                    package_size=package.size,
                    destination=package.destination
                )
                return True
            else:
                return False
        except Exception as e:
            print(f"Error loading package to truck: {e}")
            return False
    
    def rollback_load(self, count: int) -> List[Package]:
        """
        Rollback the last N packages loaded (LIFO - unload from top)
        
        Args:
            count: Number of packages to rollback
            
        Returns:
            List of packages that were rolled back
        """
        rolled_back = self.loading_stack.rollback_load(count)
        
        for package in rolled_back:
            if package.truck_id and package.truck_id in self.active_trucks:
                truck = self.active_trucks[package.truck_id]
                truck.occupied_space -= package.size
                if package in truck.packages:
                    truck.packages.remove(package)
            
            package.truck_id = None
            package.status = "stored" if package.bin_id else "pending"
            
            # Log rollback
            self.db_connection.log_shipment(
                tracking_id=package.tracking_id,
                status="rollback",
                package_size=package.size,
                destination=package.destination
            )
        
        return rolled_back
    
    def plan_shipment(
        self,
        packages: List[Package],
        truck_capacity: float,
        fragile_bundles: Optional[List[List[Package]]] = None
    ) -> Tuple[bool, List[Package]]:
        """
        Use backtracking to determine if packages can fit in a truck
        
        Args:
            packages: List of packages to ship
            truck_capacity: Available truck capacity
            fragile_bundles: Optional list of fragile package bundles
            
        Returns:
            Tuple of (success: bool, loaded_packages: List[Package])
        """
        return backtracking_cargo_loader(packages, truck_capacity, fragile_bundles)
    
    def get_package_status(self, tracking_id: str) -> Optional[Package]:
        """
        Get the current status of a package
        
        Args:
            tracking_id: Package tracking ID
            
        Returns:
            Package object if found, None otherwise
        """
        # Check conveyor
        for package in self.conveyor_queue._queue:
            if package.tracking_id == tracking_id:
                return package
        
        # Check bins
        for bin_obj in self.bin_inventory:
            for package in bin_obj.packages:
                if package.tracking_id == tracking_id:
                    return package
        
        # Check loading dock
        for package in self.loading_stack._stack:
            if package.tracking_id == tracking_id:
                return package
        
        return None
    
    def get_shipment_history(self, tracking_id: str) -> List[dict]:
        """
        Get complete shipment history from database
        
        Args:
            tracking_id: Package tracking ID
            
        Returns:
            List of shipment log entries
        """
        return self.db_connection.get_shipment_history(tracking_id)

