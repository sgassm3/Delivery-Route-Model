from typing import Optional

from distance import distance_between_addresses
from hash_table import HashTable
from package import Package
from truck import Truck


def route_truck(truck: Truck, package_hash_table: HashTable) -> float:
    """Deliver all assigned packages via greedy nearest-neighbor routing and return to hub."""
    current_address = truck.location

    while truck.packages:
        nearest_package: Optional[Package] = None
        shortest_distance = float("inf")

        for package_id in truck.packages:
            package = package_hash_table.lookup(package_id)
            if package is None:
                continue

            distance = distance_between_addresses(current_address, package.address)
            if distance < shortest_distance:
                shortest_distance = distance
                nearest_package = package

        if nearest_package is None:
            break

        truck.travel(shortest_distance)
        current_address = nearest_package.address
        truck.location = current_address
        nearest_package.delivery_time = truck.time
        truck.packages.remove(nearest_package.package_id)

    distance_to_hub = distance_between_addresses(truck.location, truck.HUB_ADDRESS)
    truck.travel(distance_to_hub)
    truck.location = truck.HUB_ADDRESS

    return truck.mileage









