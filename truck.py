from datetime import timedelta

class Truck:
    # Represents a WGUPS delivery truck

    def __init__(self, packages, departure_time):

        # list of package IDs loaded onto truck, copy is used so display_menu() outputs correctly after removals
        self.packages = packages.copy()

        # Truck's departure time
        self.departure_time = departure_time

        # Current Truck time
        self.time = departure_time

        # Truck starts at Hub
        self.location = "4001 South 700 East"

        # Truck's miles traveled
        self.mileage = 0.0

        # Max capacity per truck of 16
        self.capacity = 16

    def add_miles(self, miles):
        # Adds mileage to truck
        self.mileage += miles

    def travel(self, distance):
    # Updates mileage and time when truck travels

        # Adds mileage to distance
        self.mileage += distance

        # Getting hours traveled by dividing fixed truck speed at 18 mph
        travel_hours =  distance / 18

        # Adds time of travel to time ex) time = 8:00 am + travel_hours = 0.5 (or 30 minutes) --> time = 8:30 AM
        self.time += timedelta(hours=travel_hours)

    def package_count(self):
        # returns number of packages loaded
        return len(self.packages)

    def __str__(self):
        # returns truck data
        return (
            f"Location: {self.location}\n"
            f"Departure Time: {self.departure_time}\n"
            f"Current Time: {self.time}\n"
            f"Mileage: {round(self.mileage, 2)}\n" # rounds truck mileage to 2 decimal places
            f"Packages: {self.packages}"
        )