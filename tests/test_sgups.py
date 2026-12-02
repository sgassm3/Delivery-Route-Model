from datetime import datetime
from pathlib import Path
import sys

import pytest

# Ensure project root is importable when running pytest from any working directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import distance
from hash_table import HashTable
from load_packages import load_packages
from main import TIME_FORMAT, get_display_location
from package import Package
from truck import Truck
from truck_route import route_truck


# ---------------------------------------------------------------------------
# HashTable Unit Tests
# ---------------------------------------------------------------------------


def test_hash_table_insert_lookup_and_update():
    ht = HashTable(initial_capacity=4)
    pkg_v1 = Package(1, "195 W Oakland Ave", "Salt Lake City", "UT", "84115", "10:30 AM", "21", "")
    pkg_v2 = Package(1, "410 S State St", "Salt Lake City", "UT", "84111", "10:30 AM", "21", "")

    assert ht.insert(1, pkg_v1) is True
    assert len(ht) == 1
    assert 1 in ht
    assert ht.lookup(1).address == "195 W Oakland Ave"

    # Updating an existing key should mutate in place without increasing size
    assert ht.update(1, pkg_v2) is True
    assert len(ht) == 1
    assert ht.lookup(1).address == "410 S State St"


def test_hash_table_collisions_and_dynamic_resize():
    # Small initial capacity forces both bucket collisions and automatic resizing
    ht = HashTable(initial_capacity=4)
    for pkg_id in range(1, 25):
        pkg = Package(pkg_id, f"{pkg_id} Main St", "Salt Lake City", "UT", "84101", "EOD", "5", "")
        ht.insert(pkg_id, pkg)

    assert len(ht) == 24
    assert len(ht.table) > 4
    for pkg_id in range(1, 25):
        retrieved = ht.lookup(pkg_id)
        assert retrieved is not None
        assert retrieved.package_id == pkg_id


def test_hash_table_remove():
    ht = HashTable(initial_capacity=8)
    pkg = Package(42, "100 Center St", "Salt Lake City", "UT", "84101", "EOD", "10", "")
    ht.insert(42, pkg)

    assert ht.remove(42) is True
    assert ht.lookup(42) is None
    assert 42 not in ht
    assert len(ht) == 0
    assert ht.remove(42) is False


# ---------------------------------------------------------------------------
# Package & Status Transition Tests
# ---------------------------------------------------------------------------


def test_package_status_transitions():
    pkg = Package(6, "3060 Lester St", "West Valley City", "UT", "84119", "10:30 AM", "88", "Delayed on flight")
    pkg.delayed = True
    pkg.departure_time = datetime.strptime("09:10 AM", TIME_FORMAT)
    pkg.delivery_time = datetime.strptime("09:45 AM", TIME_FORMAT)

    # Before 9:05 AM flight arrival cutoff -> DELAYED
    assert "DELAYED" in pkg.get_status_at_time(datetime.strptime("08:30 AM", TIME_FORMAT))

    # Between 9:05 AM arrival and 9:10 AM departure -> AT HUB
    assert "AT HUB" in pkg.get_status_at_time(datetime.strptime("09:06 AM", TIME_FORMAT))

    # Between 9:10 AM departure and 9:45 AM delivery -> EN ROUTE
    assert "EN ROUTE" in pkg.get_status_at_time(datetime.strptime("09:20 AM", TIME_FORMAT))

    # At or after 9:45 AM -> Delivered
    assert "Delivered at 09:45 AM" == pkg.get_status_at_time(datetime.strptime("09:45 AM", TIME_FORMAT))


def test_package_9_address_correction_visibility():
    pkg_9 = Package(9, "300 State St", "Salt Lake City", "UT", "84103", "EOD", "2", "Wrong address listed")
    pkg_9.corrected_address = "410 S State St"
    pkg_9.corrected_zip = "84111"
    pkg_9.address_correction_time = datetime.strptime("10:20 AM", TIME_FORMAT)
    pkg_9.address = pkg_9.corrected_address
    pkg_9.zip_code = pkg_9.corrected_zip

    addr_before, zip_before = get_display_location(pkg_9, datetime.strptime("10:19 AM", TIME_FORMAT))
    assert (addr_before, zip_before) == ("300 State St", "84103")

    addr_after, zip_after = get_display_location(pkg_9, datetime.strptime("10:20 AM", TIME_FORMAT))
    assert (addr_after, zip_after) == ("410 S State St", "84111")


# ---------------------------------------------------------------------------
# Full Simulation Integration Tests (CSV Data + Routing + Deadlines)
# ---------------------------------------------------------------------------


@pytest.fixture
def simulation_results():

    distance_csv = PROJECT_ROOT / "SGUPS_Distance_Table.csv"
    packages_csv = PROJECT_ROOT / "SGUPS_Package_File.csv"

    distance.load_distance_matrix(str(distance_csv))
    ht = HashTable()
    load_packages(str(packages_csv), ht)

    pkg_9 = ht.lookup(9)
    pkg_9.corrected_address = "410 S State St"
    pkg_9.corrected_zip = "84111"
    pkg_9.address_correction_time = datetime.strptime("10:20 AM", TIME_FORMAT)
    pkg_9.address = pkg_9.corrected_address
    pkg_9.zip_code = pkg_9.corrected_zip

    truck1 = Truck([1, 13, 14, 15, 16, 19, 20, 29, 30, 31, 34, 37, 40], datetime.strptime("08:00 AM", TIME_FORMAT))
    truck2 = Truck([3, 6, 12, 17, 18, 21, 22, 23, 24, 25, 26, 35, 36, 38, 39], datetime.strptime("09:10 AM", TIME_FORMAT))
    truck3 = Truck([2, 4, 5, 7, 8, 9, 10, 11, 27, 28, 32, 33], datetime.strptime("10:20 AM", TIME_FORMAT))

    trucks = [truck1, truck2, truck3]
    for truck in trucks:
        for pkg_id in truck.packages:
            ht.lookup(pkg_id).departure_time = truck.departure_time
        route_truck(truck, ht)

    return ht, trucks


def test_symmetric_distance_lookup(simulation_results):
    hub = "4001 South 700 East"
    stop = "195 W Oakland Ave"
    d1 = distance.distance_between_addresses(hub, stop)
    d2 = distance.distance_between_addresses(stop, hub)

    assert d1 > 0
    assert d1 == pytest.approx(d2)


def test_all_packages_delivered_on_time_and_under_mileage_limit(simulation_results):
    ht, trucks = simulation_results
    total_mileage = sum(t.mileage for t in trucks)

    # SGUPS requirement: all 40 packages delivered with total fleet mileage < 140 miles
    assert len(ht) == 40
    assert total_mileage < 140.0

    # Driver 1 must return from Truck 1 before Truck 3 departs at 10:20 AM
    assert trucks[0].time <= trucks[2].departure_time

    for pkg_id in range(1, 41):
        pkg = ht.lookup(pkg_id)
        assert pkg is not None
        assert pkg.delivery_time is not None, f"Package {pkg_id} was never delivered"

        if pkg.deadline != "EOD":
            deadline_dt = datetime.strptime(pkg.deadline, TIME_FORMAT)
            assert pkg.delivery_time <= deadline_dt, (
                f"Package {pkg_id} missed deadline {pkg.deadline} "
                f"(delivered at {pkg.delivery_time.strftime(TIME_FORMAT)})"
            )