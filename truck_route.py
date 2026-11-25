from distance import distance_between_addresses

def route_truck(truck, package_hash_table):
# Delivers all packages on a truck using the nearest-neighbor algorithm

    current_address = truck.location

    # While truck has packages
    while len(truck.packages) > 0:

        # Initialize nearest package with None so program can easily compare and find one to start
        nearest_package = None

        # Initialize shortest distance with Infinity so program can easily compare and find one to start
        shortest_distance = float('inf')

        # Searching remaining packages
        for package_id in truck.packages:

            # Lookups package details in the hash table
            package = package_hash_table.lookup(package_id)

            # Gets distance between addresses to compare and find shortest path
            distance = distance_between_addresses(current_address, package.address)

            # if the distance is a new shortest_distance
            if distance < shortest_distance:

                shortest_distance = distance

                nearest_package = package

        # Travel to package location, travel function updates mileage
        truck.travel(shortest_distance)

        # Update truck location
        current_address = nearest_package.address
        truck.location = current_address

        # Record delivery time
        nearest_package.delivery_time = truck.time

        # Remove delivered package
        truck.packages.remove(nearest_package.package_id)

    # Truck returns to hub after completing deliveries
    distance_to_hub = distance_between_addresses(truck.location,"4001 South 700 East")
    truck.travel(distance_to_hub) # mileage updated again

    # Returns mileage for called truck
    return truck.mileage









