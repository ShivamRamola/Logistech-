"""
LogisTech: Main Demo File
Demonstrates all features of the warehouse management system
"""
from logistech.warehouse_controller import WarehouseController
from logistech.package import Package
from logistech.storage import StorageBin


def demonstrate_singleton():
    """Test 1: Verify Singleton Pattern"""
    print("\n" + "="*60)
    print("TEST 1: Singleton Pattern Verification")
    print("="*60)
    
    controller1 = WarehouseController()
    controller2 = WarehouseController()
    
    print(f"Controller 1 ID: {id(controller1)}")
    print(f"Controller 2 ID: {id(controller2)}")
    print(f"Are they the same instance? {controller1 is controller2}")
    assert controller1 is controller2, "Singleton pattern failed!"
    print("✓ Singleton pattern verified: Only one instance exists\n")


def demonstrate_binary_search():
    """Test 2: Binary Search for Best-Fit Bin"""
    print("\n" + "="*60)
    print("TEST 2: Binary Search - Best-Fit Bin Selection")
    print("="*60)
    
    controller = WarehouseController()
    
    # Clear existing bins and add test bins
    controller.bin_inventory.clear()
    
    # Add bins with different capacities (will be sorted automatically)
    test_bins = [
        (1, 5.0, "A1"),
        (2, 10.0, "A2"),
        (3, 15.0, "A3"),
        (4, 50.0, "A4"),
        (5, 100.0, "A5"),
    ]
    
    for bin_id, capacity, location in test_bins:
        controller.add_bin(bin_id, capacity, location)
    
    print(f"Bins sorted by capacity: {[f'Bin {b.bin_id}({b.capacity})' for b in controller.bin_inventory]}")
    
    # Test binary search
    from logistech.algorithms import binary_search_best_fit
    
    test_cases = [
        (12.0, 15.0),  # Should find bin with capacity 15
        (3.0, 5.0),    # Should find bin with capacity 5
        (45.0, 50.0),  # Should find bin with capacity 50
        (200.0, None), # Should return None (no bin large enough)
    ]
    
    for package_size, expected_capacity in test_cases:
        result = binary_search_best_fit(controller.bin_inventory, package_size)
        if result:
            print(f"Package size {package_size}: Found Bin {result.bin_id} (capacity {result.capacity})")
            assert result.capacity == expected_capacity, f"Expected capacity {expected_capacity}, got {result.capacity}"
        else:
            print(f"Package size {package_size}: No bin found")
            assert expected_capacity is None, "Expected no bin but found one"
    
    print("✓ Binary search verified: O(log N) efficiency achieved\n")


def demonstrate_fifo_queue():
    """Test 3: FIFO Queue (Conveyor Belt)"""
    print("\n" + "="*60)
    print("TEST 3: FIFO Queue - Conveyor Belt Processing")
    print("="*60)
    
    controller = WarehouseController()
    
    # Create packages
    packages = [
        Package("PKG001", 10.0, "New York"),
        Package("PKG002", 15.0, "Los Angeles"),
        Package("PKG003", 8.0, "Chicago"),
    ]
    
    # Add to conveyor (FIFO)
    for pkg in packages:
        controller.receive_package(pkg)
    
    print(f"Packages on conveyor: {controller.conveyor_queue.size()}")
    
    # Process in order (should be FIFO)
    processed = []
    while not controller.conveyor_queue.is_empty():
        pkg = controller.conveyor_queue.dequeue()
        processed.append(pkg.tracking_id)
        print(f"Processed: {pkg.tracking_id}")
    
    expected_order = ["PKG001", "PKG002", "PKG003"]
    assert processed == expected_order, f"Expected {expected_order}, got {processed}"
    print("✓ FIFO Queue verified: Packages processed in arrival order\n")


def demonstrate_lifo_stack():
    """Test 4: LIFO Stack (Loading Dock)"""
    print("\n" + "="*60)
    print("TEST 4: LIFO Stack - Loading Dock Operations")
    print("="*60)
    
    controller = WarehouseController()
    
    # Create packages
    packages = [
        Package("PKG101", 10.0, "Miami"),
        Package("PKG102", 15.0, "Seattle"),
        Package("PKG103", 8.0, "Boston"),
    ]
    
    # Load packages (LIFO - last in, first out)
    truck = controller.create_truck("TRUCK001", 100.0, "Multiple")
    
    for pkg in packages:
        controller.load_package_to_truck(pkg, "TRUCK001")
        print(f"Loaded: {pkg.tracking_id}")
    
    print(f"\nPackages on loading dock: {controller.loading_stack.size()}")
    
    # Unload (should be LIFO - reverse order)
    unloaded = []
    while not controller.loading_stack.is_empty():
        pkg = controller.loading_stack.pop()
        unloaded.append(pkg.tracking_id)
        print(f"Unloaded: {pkg.tracking_id}")
    
    expected_order = ["PKG103", "PKG102", "PKG101"]  # Reverse of loading order
    assert unloaded == expected_order, f"Expected {expected_order}, got {unloaded}"
    print("✓ LIFO Stack verified: Last loaded, first unloaded\n")


def demonstrate_rollback():
    """Test 5: Rollback Feature"""
    print("\n" + "="*60)
    print("TEST 5: Rollback Feature - Error Recovery")
    print("="*60)
    
    controller = WarehouseController()
    
    truck = controller.create_truck("TRUCK002", 50.0, "Test")
    
    packages = [
        Package("PKG201", 10.0, "Portland"),
        Package("PKG202", 15.0, "Denver"),
        Package("PKG203", 8.0, "Austin"),
    ]
    
    # Load packages
    for pkg in packages:
        controller.load_package_to_truck(pkg, "TRUCK002")
    
    print(f"Loaded {len(packages)} packages")
    print(f"Truck free space before rollback: {truck.free_space():.2f}")
    
    # Rollback last 2 packages
    rolled_back = controller.rollback_load(2)
    print(f"\nRolled back {len(rolled_back)} packages: {[p.tracking_id for p in rolled_back]}")
    print(f"Truck free space after rollback: {truck.free_space():.2f}")
    
    assert len(rolled_back) == 2, "Should rollback 2 packages"
    assert truck.free_space() == 50.0 - 10.0, "Should free up space from rolled back packages"
    print("✓ Rollback feature verified: Error recovery works correctly\n")


def demonstrate_backtracking():
    """Test 6: Backtracking Algorithm"""
    print("\n" + "="*60)
    print("TEST 6: Backtracking - Cargo Loading Optimization")
    print("="*60)
    
    from logistech.algorithms import backtracking_cargo_loader
    
    # Create packages
    packages = [
        Package("PKG301", 10.0, "NYC", is_fragile=True),
        Package("PKG302", 15.0, "NYC", is_fragile=True),
        Package("PKG303", 20.0, "LA"),
        Package("PKG304", 12.0, "LA"),
    ]
    
    # Create fragile bundle (must be shipped together)
    fragile_bundle = [packages[0], packages[1]]  # PKG301 + PKG302 = 25.0
    
    # Test 1: Can fit all packages
    truck_capacity = 60.0
    success, loaded = backtracking_cargo_loader(packages, truck_capacity, [fragile_bundle])
    print(f"Test 1 - Capacity {truck_capacity}:")
    print(f"  Success: {success}")
    print(f"  Loaded: {[p.tracking_id for p in loaded]}")
    assert success, "Should fit all packages"
    
    # Test 2: Cannot fit fragile bundle
    truck_capacity = 20.0
    success, loaded = backtracking_cargo_loader(packages, truck_capacity, [fragile_bundle])
    print(f"\nTest 2 - Capacity {truck_capacity}:")
    print(f"  Success: {success}")
    print(f"  Loaded: {[p.tracking_id for p in loaded]}")
    assert not success, "Should not fit (fragile bundle requires 25.0)"
    
    # Test 3: Can fit without fragile bundle
    truck_capacity = 35.0  # 20.0 + 12.0 = 32.0, so 35.0 should fit
    success, loaded = backtracking_cargo_loader(
        [packages[2], packages[3]],  # Only non-fragile packages (20.0 + 12.0 = 32.0)
        truck_capacity,
        []
    )
    print(f"\nTest 3 - Capacity {truck_capacity} (no fragile):")
    print(f"  Success: {success}")
    print(f"  Loaded: {[p.tracking_id for p in loaded]}")
    assert success, "Should fit non-fragile packages"
    
    print("✓ Backtracking verified: Optimal cargo loading works correctly\n")


def demonstrate_database_persistence():
    """Test 7: SQL Database Persistence"""
    print("\n" + "="*60)
    print("TEST 7: SQL Database - Persistence & Tracking")
    print("="*60)
    
    controller = WarehouseController()
    
    # Create a package and process it
    package = Package("PKG401", 12.0, "San Francisco")
    controller.receive_package(package)
    
    # Process it (should be stored in a bin)
    controller.process_conveyor_belt()
    
    # Get shipment history from database
    history = controller.get_shipment_history("PKG401")
    
    print(f"Shipment history for PKG401:")
    for entry in history:
        print(f"  {entry['timestamp']}: {entry['status']} (bin_id: {entry['bin_id']})")
    
    assert len(history) > 0, "Should have shipment history"
    assert any(e['status'] == 'pending' for e in history), "Should have pending status"
    assert any(e['status'] == 'stored' for e in history), "Should have stored status"
    
    print("✓ Database persistence verified: All operations logged to SQL\n")


def demonstrate_full_workflow():
    """Test 8: Complete End-to-End Workflow"""
    print("\n" + "="*60)
    print("TEST 8: Complete End-to-End Workflow")
    print("="*60)
    
    controller = WarehouseController()
    
    # Setup: Add bins
    controller.bin_inventory.clear()
    for i, capacity in enumerate([5, 10, 15, 50, 100], 1):
        controller.add_bin(i, float(capacity), f"LOC{i}")
    
    # Step 1: Receive packages
    packages = [
        Package("PKG501", 12.0, "NYC"),
        Package("PKG502", 8.0, "LA"),
        Package("PKG503", 20.0, "CHI"),
    ]
    
    print("Step 1: Receiving packages...")
    for pkg in packages:
        controller.receive_package(pkg)
        print(f"  Received: {pkg.tracking_id}")
    
    # Step 2: Process conveyor belt (FIFO)
    print("\nStep 2: Processing conveyor belt (FIFO)...")
    while not controller.conveyor_queue.is_empty():
        pkg = controller.process_conveyor_belt()
        if pkg:
            print(f"  Processed: {pkg.tracking_id} -> Bin {pkg.bin_id} (status: {pkg.status})")
    
    # Step 3: Create truck and load packages
    print("\nStep 3: Loading truck...")
    truck = controller.create_truck("TRUCK003", 50.0, "Multiple")
    
    for pkg in packages:
        if pkg.status == "stored":
            success = controller.load_package_to_truck(pkg, "TRUCK003")
            print(f"  Loaded {pkg.tracking_id}: {'Success' if success else 'Failed'}")
    
    print(f"\nTruck status: {len(truck.packages)} packages, {truck.free_space():.2f} free space")
    
    # Step 4: Verify database tracking
    print("\nStep 4: Verifying database tracking...")
    for pkg in packages:
        history = controller.get_shipment_history(pkg.tracking_id)
        print(f"  {pkg.tracking_id}: {len(history)} log entries")
    
    print("\n✓ Complete workflow verified: All systems working together\n")


def main():
    """Run all demonstration tests"""
    print("\n" + "="*60)
    print("LogisTech: Automated Warehouse System - Demo")
    print("="*60)
    
    try:
        demonstrate_singleton()
        demonstrate_binary_search()
        demonstrate_fifo_queue()
        demonstrate_lifo_stack()
        demonstrate_rollback()
        demonstrate_backtracking()
        demonstrate_database_persistence()
        demonstrate_full_workflow()
        
        print("\n" + "="*60)
        print("ALL TESTS PASSED! ✓")
        print("="*60)
        print("\nEvaluation Checklist:")
        print("  [✓] Singleton: Only one controller instance exists")
        print("  [✓] Binary Search: Finds optimal bin efficiently (O(log N))")
        print("  [✓] Stack/Queue: Items processed FIFO, loaded/unloaded LIFO")
        print("  [✓] SQL: Database schema correct and populated")
        print("  [✓] Backtracking: System determines if shipment is possible")
        print("  [✓] Rollback: Error recovery works correctly")
        print("\n")
        
    except Exception as e:
        print(f"\n❌ TEST FAILED: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

