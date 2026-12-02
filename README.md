# SGUPS Delivery Routing Simulation

A Python-based vehicle routing and package tracking simulation designed to solve a constrained multi-truck delivery problem. The system models 40 time-sensitive deliveries across 27 Salt Lake City locations using a custom-built chained hash table and a greedy nearest-neighbor routing engine.

## Key Features

* **Custom Chained Hash Table (`hash_table.py`):** Implements dynamic bucket resizing (load factor threshold `0.75`), collision chaining, and $O(1)$ average-time package lookups without relying on Python's built-in `dict`.

* **Constraint-Aware Route Optimization (`truck_route.py`):** Computes efficient delivery sequences using a nearest-neighbor heuristic over a symmetric distance matrix while accounting for:

  * **Strict Delivery Deadlines:** `9:00 AM`, `10:30 AM`, and `EOD` (End of Day) commitments across 3 trucks (16-package capacity each).

  * **Multi-Driver Scheduling:** Coordinates 2 drivers across 3 trucks (Driver 1 completes Truck 1 and returns to the hub before departing with Truck 3).

  * **Delayed Arrivals & Mid-Route Updates:** Handles flight-delayed packages arriving at `9:05 AM` and dynamically applies Package 9's address correction at `10:20 AM`.

* **Interactive CLI Query Engine (`main.py`):** Allows users to inspect single-package details, view a full fleet status snapshot at any timestamp (`HH:MM AM/PM`), and review per-truck and total fleet mileage.

* **Automated Test Suite (`tests/test_sgups.py`):** Validates hash table resizing/collisions, distance symmetry, package status transitions, and full-simulation deadline compliance.

## Project Structure

```
sgups-routing-system/
├── main.py                     # CLI entry point, truck scheduling, and simulation runner
├── hash_table.py               # Custom chained hash table with dynamic resizing
├── distance.py                 # CSV distance matrix loader and symmetric lookup helpers
├── load_packages.py            # CSV package parser and initial state loader
├── package.py                  # Package domain model and timestamp status evaluator
├── truck.py                    # Truck model tracking capacity, time progression, and mileage
├── truck_route.py              # Nearest-neighbor routing algorithm
├── SGUPS_Distance_Table.csv    # Pairwise mileage matrix across hub and delivery stops
├── SGUPS_Package_File.csv      # 40-package manifest with deadlines, weights, and special notes
├── tests/
│   └── test_sgups.py           # Pytest suite verifying data structures and routing rules
└── README.md

```

## Getting Started

### Prerequisites

* Python 3.9 or higher

* `pytest` (optional, for running the automated test suite)

### Running the Simulation

1. Clone the repository and navigate to the project directory:

   ```
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   cd YOUR_REPO_NAME
   
   ```

2. Run the interactive CLI application:

   ```
   python main.py
   
   ```

### Running the Test Suite

Install `pytest` if needed and run the unit and integration tests from the project root:

```
pip install pytest
pytest -v

```

## Sample CLI Usage

```
SGUPS Delivery Routing System
1. View Single Package Status
2. View All Packages Status
3. View Fleet Mileage Summary
4. Exit
Select an option (1-4): 1
Enter Package ID: 9
Enter time (HH:MM AM/PM): 10:00 AM

Package ID: 9
Address:    300 State St
City:       Salt Lake City
Zip:        84103
Deadline:   EOD
Weight:     2
Status:     AT HUB (Expected Delivery Time: 11:03 AM)

```

## Algorithmic Complexity

| Operation / Component | Time Complexity | Space Complexity | Notes | 
| ----- | ----- | ----- | ----- | 
| Hash Table Insert / Lookup | $O(1)$ average ($O(n)$ worst) | $O(n)$ | Automatic 2x resize at load factor $> 0.75$ | 
| Distance Matrix Lookup | $O(V)$ address index lookup | $O(V^2)$ | Symmetric triangular CSV matrix ($V = 27$ locations) | 
| Nearest-Neighbor Routing | $O(k^2)$ per truck | $O(k)$ | $k \le 16$ packages per truck; returns to hub after final stop | 

## Potential Future Enhancements

* **2-Opt Post-Optimization:** Apply a local search 2-opt swap pass after nearest-neighbor routing to further reduce total fleet mileage while preserving deadline constraints.

* **Index Map in `distance.py`:** Cache `address -> index` in a lookup map so pairwise distance queries run in $O(1)$ rather than scanning `address_list`.