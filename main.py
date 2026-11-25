# Student ID: 013073560

from datetime import datetime

from hash_table import HashTable
from truck import Truck
from distance import load_distance_matrix
from load_packages import load_packages
from truck_route import route_truck

def display_menu(package_hash_table, total_mileage, truck1_packages, truck2_packages, truck3_packages, truck1, truck2, truck3):
# Displays the user interface

    while True:
        # Gives user option to enter desired input
        print()
        print("WGUPS Delivery System")
        print("1. View Package Status")
        print("2. View All Packages")
        print("3. View Total Mileage")
        print("4. Exit")

        choice = input("Enter menu option: ")


        if choice == "1": # Part B utilizes look-up function to display package data
            package_id = int(input("Package ID: ")) # user inputs a valid package ID

            time_input = input("Package Status at Enter time (HH:MM AM/PM): ") # user input a valid time to show a package status at specified input time

            query_time = datetime.strptime(time_input,"%I:%M %p") # converts time

            package = package_hash_table.lookup(package_id) #  Object created to retrieve data from hash table

            # Package 9 address correction occurs at 10:20 AM
            if package.package_id == 9 and query_time < package.address_correction_time:
                display_address = package.original_address
                display_zip = package.original_zip
            else:
                display_address = package.address
                display_zip = package.zip_code

            # Prints Package data at specified time
            print()
            print(f"Package ID: {package.package_id}")
            print(f"Address: {display_address}")
            print(f"City: {package.city}")
            print(f"Zip: {display_zip}")
            print(f"Deadline: {package.deadline}")
            print(f"Weight: {package.weight}")
            print(f"Status: {package.get_status_at_time(query_time)}")

        elif choice == "2": # Part D All package's data

            time_input = input("Enter time (HH:MM AM/PM): ") # Enter time to view status of all packages

            query_time = datetime.strptime(time_input,"%I:%M %p") # convert time

            # List containing tuples to easily show which packages are in which truck
            trucks = [("Truck 1", truck1_packages),("Truck 2", truck2_packages),("Truck 3", truck3_packages)]

            # Formatted for readability
            print()
            print(
                f"{'ID':<3} | " # Left aligned with field width of 3 characters
                f"{'Truck':<7} | " # Left aligned with field width of 7 characters
                f"{'Address':<30} | " # Left aligned with field width of 30 characters
                f"{'City':<15} | " # Left aligned with field width of 15 characters
                f"{'Zip':<5} | " # Left aligned with field width of 5 characters
                f"{'Wt':<3} | " # Left aligned with field width of 3 characters
                f"{'Deadline':<8} | " # Left aligned with field width of 8 characters
                f"{'Status'}" # status
            )
            print("-" * 140)


            for truck_name, package_list in trucks: # First loop for trucks

                print()

                for package_id in package_list: # Nested loop to print packages in each truck
                    package = package_hash_table.lookup(package_id) # Object created to retrieve data from hash table

                    # check if package 9 and before 10:20 AM
                    if package.package_id == 9 and query_time < package.address_correction_time:
                        # Package 9 set to initial incorrect address data
                        display_address = package.original_address
                        display_zip = package.original_zip
                    else:
                        # Package 9 and set to correct address data
                        display_address = package.address
                        display_zip = package.zip_code

                    # REVISION correctly displays needed data to validate requirements
                    # Formatted for readability
                    print(
                        f"{package.package_id:<3} | " # Left aligned with field width of 3 characters
                        f"{truck_name:<7} | " # Left aligned with field width of 7 characters
                        f"{display_address[:30]:<30} | " # Left aligned with field width of 30 characters
                        f"{package.city[:15]:<15} | " # Left aligned with field width of 15 characters
                        f"{display_zip:<5} | " # Left aligned with field width of 5 characters
                        f"{package.weight:<3} | " # Left aligned with field width of 3 characters
                        f"{package.deadline:<8} | " # Left aligned with field width of 8 characters
                        f"{package.get_status_at_time(query_time)}" # satus
                    )


        elif choice == "3": # Part E Total Mileage

            print()
            print("WGUPS Delivery Complete")
            print("Truck 1 Mileage:", round(truck1.mileage, 2))
            print("Truck 2 Mileage:", round(truck2.mileage, 2))
            print("Truck 3 Mileage:", round(truck3.mileage, 2))
            print(f"Total Mileage: {round(total_mileage, 2)}")
            print()

        elif choice == "4": # Exit message
            print("Goodbye")
            break

        else: # Invalid input
            print(
                "Invalid selection."
            )


def main():
    # Create hash table
    package_hash_table = HashTable()

    # Load packages into hash table
    load_packages("WGUPS_Package_File.csv", package_hash_table)

    # Update package 9 to correct address data
    package9 = package_hash_table.lookup(9) # object created to retrieve data
    package9.corrected_address = "410 S State St" # correct address
    package9.corrected_zip = "84111"
    package9.address_correction_time = datetime.strptime("10:20 AM","%I:%M %p") # At 10:20 AM WGUPS will know correct address data
    package9.address = package9.corrected_address # set address at the correct address
    package9.zip_code = package9.corrected_zip

    # Load distance matrix with addresses and distances
    load_distance_matrix("WGUPS_Distance_Table.csv")

    # Trucks departure times
    truck1_departure = datetime.strptime("08:00 AM", "%I:%M %p") # Driver 1 takes truck1 and returns in time to take truck3
    truck2_departure = datetime.strptime("09:10 AM", "%I:%M %p") # Driver 2 takes truck2
    # truck1 route takes 1.89 hours (34.0 miles / 18 fixed mph) Driver 1 should return at 09:53 AM, giving them enough time to take truck3 at 10:20 AM
    truck3_departure = datetime.strptime("10:20 AM", "%I:%M %p")

    # I tested out a couple different scenarios and these package assignment met requirements
    # Package 15 due by 9:00 AM and all the other is truck1 due by 10:30 AM
    truck1_packages = [1, 13, 14, 15, 16, 19, 20, 29, 30, 31, 34, 37, 40]
    # Packages 6 and 25 due by 10:30
    truck2_packages = [3, 6, 12, 17, 18, 21, 22, 23, 24, 25, 26, 35, 36, 38, 39]
    # package_id of 9 leaves at 10:20 (address now known) and all other packages due by end of day
    truck3_packages = [2, 4, 5, 7, 8, 9, 10, 11, 27, 28, 32, 33]

    # Initialize trucks with packages and departure time
    truck1 = Truck(
        truck1_packages,
        truck1_departure
    )

    truck2 = Truck(
        truck2_packages,
        truck2_departure
    )

    truck3 = Truck(
        truck3_packages,
        truck3_departure
    )

    # Setting package departure times for each package in each truck
    for package_id in truck1.packages:
        package = package_hash_table.lookup(package_id)

        package.departure_time = truck1.departure_time

    for package_id in truck2.packages:
        package = package_hash_table.lookup(package_id)

        package.departure_time = truck2.departure_time

    for package_id in truck3.packages:
        package = package_hash_table.lookup(package_id)

        package.departure_time = truck3.departure_time

    # Calling nearest-neighbor algorith for each truck to find an efficient delivery route
    route_truck(truck1,package_hash_table)

    route_truck(truck2,package_hash_table)

    route_truck(truck3,package_hash_table)

    # Part E Calculate total mileage
    total_mileage = (truck1.mileage + truck2.mileage + truck3.mileage)

    # Check to see if each package was delivered
    """delivered_count = 0

    for package_id in range(1, 41):

        package = package_hash_table.lookup(package_id)

        if package.delivery_time is not None:
            delivered_count += 1
    print()
    print("Delivered:", delivered_count) """

    # Part D user interface
    display_menu(package_hash_table, total_mileage, truck1_packages, truck2_packages, truck3_packages, truck1, truck2, truck3)


if __name__ == "__main__":
    main()








