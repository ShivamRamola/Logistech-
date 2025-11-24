# LogisTech: Automated Warehouse System

LogisTech is a small simulation of how a warehouse handles incoming packages, assigns them to storage bins, and loads them onto trucks.  
The project focuses mainly on backend logic, data structures, and simple SQL logging.

The goal was to recreate how real warehouse processes work using **Python**, a few classic algorithms, and a clean object-oriented approach.

---

## 🎯 Overview

Warehouses deal with challenges like:

- Choosing the right-sized bin for each package  
- Keeping packages in the correct processing order  
- Loading trucks properly  
- Maintaining a record of all actions  

This project models these operations using:

- **FIFO Queue** → for incoming packages  
- **LIFO Stack** → for truck loading  
- **Binary Search** → for selecting a suitable bin  
- **Backtracking** → to check if a group of packages can fit in a truck  
- **SQLite** → to log everything that happens  

---

## 🏗️ System Design

### **Singleton Controller**
A single controller class coordinates everything (bins, trucks, packages).  
Only one instance can exist, which keeps the system consistent.

### **Conveyor Belt (Queue)**
Packages arrive and are added to a FIFO queue so processing happens in arrival order.

### **Loading Dock (Stack)**
Truck loading is done in LIFO order.  
Rollback is supported by popping elements from the stack.

### **Binary Search for Bins**
Bins are sorted by capacity.  
When a package arrives, binary search helps quickly find a suitable bin instead of scanning all bins manually.

### **Backtracking for Shipment Check**
Before putting multiple packages into a truck, backtracking helps determine whether they can all fit within the remaining capacity.

### **SQLite Logging**
All actions are stored in a database:  
- When a package is assigned to a bin  
- When a package is loaded into a truck  
- Status updates  

The database is created automatically when the program runs.

---

## 📁 Project Structure

Logistech/
├── logistech/
│ ├── init.py
│ ├── warehouse_controller.py
│ ├── storage.py
│ ├── package.py
│ ├── conveyor.py
│ ├── loading_dock.py
│ ├── algorithms.py
│ └── database.py
├── main.py
├── requirements.txt
└── README.md


---

## 🚀 Getting Started

### Requirements
- Python 3.8 or above  
- Uses only built-in Python modules + SQLite

### Run the project


This will run a small demo showing how packages flow through the system.

---

## 🧪 Example Usage

```python
from logistech.warehouse_controller import WarehouseController
from logistech.package import Package

controller = WarehouseController()

# Add bins
controller.add_bin(1, 10.0, "A1")
controller.add_bin(2, 20.0, "A2")
controller.add_bin(3, 50.0, "A3")

# Receive package
pkg = Package("PKG001", 15.0, "New York")
controller.receive_package(pkg)

# Process conveyor belt
controller.process_conveyor_belt()

# Create a truck and load a package
truck = controller.create_truck("TRUCK001", 100.0, "NYC")
controller.load_package_to_truck(pkg, "TRUCK001")

# Get logs for a package
history = controller.get_shipment_history("PKG001")

🔍 Key Features
Smart Bin Selection

Uses binary search to quickly find the smallest bin that can still fit the package.

Package Flow Control

Packages are processed in arrival order using a queue.

Truck Loading

A stack structure helps simulate the real-world “last in, first out” loading process.

Shipment Planner

Before loading multiple items, backtracking checks whether they can fit together.

Complete Tracking

Every major step is added to a SQLite database so the system maintains a simple audit trail.

📊 Database Tables
bin_configuration

bin_id

capacity

location

occupied_space

shipment_logs

id

tracking_id

bin_id

truck_id

timestamp

status

destination

package_size

🔎 What I Learned

Working on this project helped me understand:

Using queues and stacks for real-world problems

How binary search applies to sorted data

How backtracking works for feasibility checks

Managing small SQL databases from Python

Organizing code in a modular, object-oriented structure

⚠️ Limitations / Future Improvements

Some things that can be added later:

Better error handling

More detailed truck logic

Support for larger datasets

Real API endpoints (not required for this task)

Concurrency handling

👨‍💻 Author

Capstone project implementation for warehouse process simulation.
Designed and built as part of a backend learning assignment.
