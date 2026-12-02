from datetime import datetime
from typing import List, Optional, Tuple

from distance import load_distance_matrix
from hash_table import HashTable
from load_packages import load_packages
from package import Package
from truck import Truck
from truck_route import route_truck

TIME_FORMAT = "%I:%M %p"


def prompt_time(prompt_text: str = "Enter time (HH:MM AM/PM): ") -> datetime:
    """Prompt the user until a valid 12-hour timestamp is entered."""
    while True:
        raw_input = input(prompt_text).strip()
        try:
            return datetime.strptime(raw_input, TIME_FORMAT)
        except ValueError:
            print("Invalid time format. Please use HH:MM AM/PM (e.g., 10:15 AM).")


def prompt_package_id(package_hash_table: HashTable) -> Optional[Package]:
    """Prompt the user for a package ID and return the matching Package, or None if invalid."""
    raw_input = input("Enter Package ID: ").strip()
    try:
        package_id = int(raw_input)
    except ValueError:
        print("Invalid Package ID. Please enter a numeric ID.")
        return None

    package = package_hash_table.lookup(package_id)
    if package is None:
        print(f"Package ID {package_id} not found.")
        return None

    return package


def get_display_location(package: Package, query_time: datetime) -> Tuple[str, str]:
    """Return the active address and zip code for a package at query_time."""
    if (
        package.address_correction_time is not None
        and query_time < package.address_correction_time
    ):
        return package.original_address, package.original_zip
    return package.address, package.zip_code


def print_single_package_status(package: Package, query_time: datetime) -> None:
    """Display formatted details and delivery status for a single package."""
    display_address, display_zip = get_display_location(package, query_time)

    print()
    print(f"Package ID: {package.package_id}")
    print(f"Address:    {display_address}")
    print(f"City:       {package.city}")
    print(f"Zip:        {display_zip}")
    print(f"Deadline:   {package.deadline}")
    print(f"Weight:     {package.weight}")
    print(f"Status:     {package.get_status_at_time(query_time)}")


def print_all_packages_status(
    package_hash_table: HashTable,
    trucks: List[Tuple[str, List[int]]],
    query_time: datetime,
) -> None:
    """Display a tabular snapshot of all packages across trucks at query_time."""
    print()
    print(
        f"{'ID':<3} | "
        f"{'Truck':<7} | "
        f"{'Address':<30} | "
        f"{'City':<15} | "
        f"{'Zip':<5} | "
        f"{'Wt':<3} | "
        f"{'Deadline':<8} | "
        f"{'Status'}"
    )
    print("-" * 125)

    for truck_name, package_ids in trucks:
        print()
        for package_id in package_ids:
            package = package_hash_table.lookup(package_id)
            if package is None:
                continue

            display_address, display_zip = get_display_location(package, query_time)
            print(
                f"{package.package_id:<3} | "
                f"{truck_name:<7} | "
                f"{display_address[:30]:<30} | "
                f"{package.city[:15]:<15} | "
                f"{display_zip:<5} | "
                f"{package.weight:<3} | "
                f"{package.deadline:<8} | "
                f"{package.get_status_at_time(query_time)}"
            )


def display_menu(
    package_hash_table: HashTable,
    total_mileage: float,
    truck_manifests: List[Tuple[str, List[int]]],
    trucks: List[Truck],
) -> None:
    """Run the interactive CLI menu for querying package statuses and fleet mileage."""
    while True:
        print("\nSGUPS Delivery Routing System")
        print("1. View Single Package Status")
        print("2. View All Packages Status")
        print("3. View Fleet Mileage Summary")
        print("4. Exit")

        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            package = prompt_package_id(package_hash_table)
            if package is not None:
                query_time = prompt_time()
                print_single_package_status(package, query_time)

        elif choice == "2":
            query_time = prompt_time()
            print_all_packages_status(package_hash_table, truck_manifests, query_time)

        elif choice == "3":
            print("\nSGUPS Fleet Mileage Summary")
            for idx, truck in enumerate(trucks, start=1):
                print(f"Truck {idx} Mileage: {truck.mileage:.2f} miles")
            print(f"Total Mileage:   {total_mileage:.2f} miles\n")

        elif choice == "4":
            print("Exiting SGUPS Delivery Routing System.")
            break

        else:
            print("Invalid selection. Please enter a number from 1 to 4.")


def main() -> None:
    package_hash_table = HashTable()
    load_packages("SGUPS_Package_File.csv", package_hash_table)

    # Apply mid-route address correction for Package 9 (effective 10:20 AM)
    package_9 = package_hash_table.lookup(9)
    if package_9 is not None:
        package_9.corrected_address = "410 S State St"
        package_9.corrected_zip = "84111"
        package_9.address_correction_time = datetime.strptime("10:20 AM", TIME_FORMAT)
        package_9.address = package_9.corrected_address
        package_9.zip_code = package_9.corrected_zip

    load_distance_matrix("SGUPS_Distance_Table.csv")

    # Configure truck departure times (Driver 1 completes Truck 1 before departing with Truck 3)
    truck1_departure = datetime.strptime("08:00 AM", TIME_FORMAT)
    truck2_departure = datetime.strptime("09:10 AM", TIME_FORMAT)
    truck3_departure = datetime.strptime("10:20 AM", TIME_FORMAT)

    # Package manifests balanced by deadline, delay, and truck constraints
    truck1_packages = [1, 13, 14, 15, 16, 19, 20, 29, 30, 31, 34, 37, 40]
    truck2_packages = [3, 6, 12, 17, 18, 21, 22, 23, 24, 25, 26, 35, 36, 38, 39]
    truck3_packages = [2, 4, 5, 7, 8, 9, 10, 11, 27, 28, 32, 33]

    truck1 = Truck(truck1_packages, truck1_departure)
    truck2 = Truck(truck2_packages, truck2_departure)
    truck3 = Truck(truck3_packages, truck3_departure)

    trucks = [truck1, truck2, truck3]

    for truck in trucks:
        for package_id in truck.packages:
            package = package_hash_table.lookup(package_id)
            if package is not None:
                package.departure_time = truck.departure_time
        route_truck(truck, package_hash_table)

    total_mileage = sum(truck.mileage for truck in trucks)
    truck_manifests = [
        ("Truck 1", truck1_packages),
        ("Truck 2", truck2_packages),
        ("Truck 3", truck3_packages),
    ]

    display_menu(package_hash_table, total_mileage, truck_manifests, trucks)


if __name__ == "__main__":
    main()







