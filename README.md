# LogisTech: Automated Warehouse System

A centralized warehouse orchestration system designed to efficiently store incoming inventory, manage truck loading, and ensure comprehensive tracking through a relational database.

## 🎯 Project Overview

**LogisTech** solves critical warehouse management challenges:
- **Shipping Air:** Optimizes bin selection to minimize wasted space
- **Item Damage:** Ensures proper size matching using binary search
- **Loading Inefficiency:** Manages truck loading with LIFO stack operations

## 🏗️ Architecture

### Design Patterns

1. **Singleton Pattern** - `WarehouseController`
   - Single source of truth for inventory space and truck schedules
   - Prevents conflicts in multi-threaded environments

2. **FIFO Queue** - `ConveyorBelt`
   - Processes packages in arrival order
   - Simulates real-world conveyor belt operations

3. **LIFO Stack** - `LoadingDock`
   - Manages truck loading operations
   - Supports rollback for error recovery

### Algorithmic Modules

1. **Binary Search** - Best-Fit Bin Selection
   - O(log N) time complexity
   - Efficiently finds smallest bin that fits a package
   - Critical for systems with 1 million+ bins

2. **Backtracking** - Cargo Loading Optimization
   - Determines if packages can fit in truck capacity
   - Handles fragile bundles that must ship together
   - Optimizes space utilization

### Database Persistence

- **SQLite Database** for data persistence
- **Schema:**
  - `bin_configuration`: Stores bin inventory
  - `shipment_logs`: Tracks all package movements
- **Features:**
  - Automatic schema initialization
  - Transaction support with rollback
  - Complete audit trail

## 📁 Project Structure

```
Logistech/
├── logistech/
│   ├── __init__.py              # Package initialization
│   ├── warehouse_controller.py  # Singleton controller
│   ├── storage.py               # StorageUnit, StorageBin, DeliveryTruck
│   ├── package.py               # Package class
│   ├── conveyor.py              # FIFO Queue implementation
│   ├── loading_dock.py          # LIFO Stack implementation
│   ├── algorithms.py            # Binary search & backtracking
│   └── database.py              # SQL persistence layer
├── main.py                      # Demo and test suite
├── requirements.txt             # Dependencies
└── README.md                    # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- No external dependencies (uses only standard library)

### Installation

1. Clone or download the project
2. Navigate to the project directory:
   ```bash
   cd Logistech
   ```

3. Run the demo:
   ```bash
   python main.py
   ```

### Usage Example

```python
from logistech.warehouse_controller import WarehouseController
from logistech.package import Package

# Get the singleton controller
controller = WarehouseController()

# Add storage bins
controller.add_bin(1, 10.0, "A1")
controller.add_bin(2, 20.0, "A2")
controller.add_bin(3, 50.0, "A3")

# Receive a package
package = Package("PKG001", 15.0, "New York")
controller.receive_package(package)

# Process the conveyor belt (FIFO)
controller.process_conveyor_belt()

# Create a truck and load packages
truck = controller.create_truck("TRUCK001", 100.0, "NYC")
controller.load_package_to_truck(package, "TRUCK001")

# Get shipment history
history = controller.get_shipment_history("PKG001")
```

## ✅ Evaluation Checklist

- [x] **Singleton:** Cannot create two controllers (verified in tests)
- [x] **Binary Search:** Finds optimal bin efficiently (O(log N))
- [x] **Stack/Queue:** Items processed FIFO, loaded/unloaded LIFO
- [x] **SQL:** Database schema correct and populated
- [x] **Backtracking:** Determines if shipment is possible/impossible
- [x] **Error Handling:** Try-except blocks for database operations
- [x] **Rollback:** Loading dock supports error recovery

## 🔍 Key Features

### 1. Smart Storage (Binary Search)
- Automatically finds the best-fit bin for each package
- Minimizes wasted space
- Handles millions of bins efficiently

### 2. Shipment Planning (Backtracking)
- Optimizes truck loading
- Handles fragile bundles
- Determines feasibility before loading

### 3. Complete Tracking
- Every operation logged to database
- Full audit trail for each package
- Status tracking: pending → stored → loaded → shipped

### 4. Error Recovery
- Rollback feature for loading errors
- Database transaction support
- Graceful error handling

## 🧪 Testing

Run the comprehensive test suite:

```bash
python main.py
```

The test suite verifies:
- Singleton pattern implementation
- Binary search efficiency
- FIFO queue operations
- LIFO stack operations
- Rollback functionality
- Backtracking algorithm
- Database persistence
- End-to-end workflow

## 📊 Database Schema

### bin_configuration
- `bin_id` (INTEGER PRIMARY KEY)
- `capacity` (REAL)
- `location_code` (TEXT)
- `occupied_space` (REAL)

### shipment_logs
- `id` (INTEGER PRIMARY KEY AUTOINCREMENT)
- `tracking_id` (TEXT)
- `bin_id` (INTEGER, FOREIGN KEY)
- `truck_id` (TEXT)
- `timestamp` (DATETIME)
- `status` (TEXT)
- `package_size` (REAL)
- `destination` (TEXT)

## 🎓 Learning Outcomes

This project demonstrates:
- **Design Patterns:** Singleton, Abstract Factory
- **Data Structures:** Queue, Stack, Sorted Lists
- **Algorithms:** Binary Search, Backtracking
- **Database:** SQL persistence, transactions
- **OOP:** Inheritance, abstraction, encapsulation
- **Error Handling:** Try-except, rollback mechanisms

## 📝 Notes

- The database file (`warehouse.db`) is created automatically on first run
- All operations are logged to the database for audit purposes
- The system maintains sorted bin inventory for efficient binary search
- Fragile bundles in backtracking must be shipped together or not at all

## 👨‍💻 Author

Capstone Project - Backend Lead for E-commerce Fulfillment Center

## 📄 License

This project is part of a capstone assignment.

