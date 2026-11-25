from datetime import datetime

class Package:
    # Represents a single WGUPS package
    # objects are stored in the hash table with the package_id key
    def __init__(self, package_id, address, city, state, zip_code, deadline, weight, note):

        # Package data
        self.package_id = int(package_id)
        self.address = address
        self.city = city
        self.state = state
        self.zip_code = zip_code
        self.deadline = deadline
        self.weight = weight
        self.note = note

        # Delivery tracking data used in get_status_at_time to store and return status rather than stored as separate value
        self.departure_time = None
        self.delivery_time = None

        # for delayed packages 6,25,28, and 32
        self.delayed = False

        # for updating package 9's address
        self.original_address = address
        self.original_zip = zip_code
        self.corrected_address = None
        self.corrected_zip = None
        self.address_correction_time = None

    def get_status_at_time(self, query_time):
        #Return status of the package at a specific time

        # Formate delayed cutoff time of 9:05 AM for delayed packages
        delayed_cutoff = datetime.strptime("09:05 AM","%I:%M %p")

        # Delayed packages before arrival at hub
        if self.delayed and query_time < delayed_cutoff:
            return (f"DELAYED "
                    f"(Expected Delivery Time: {self.delivery_time.strftime('%I:%M %p')})"
            )


        # if delivered with delivery time
        if self.delivery_time is not None and query_time >= self.delivery_time:
            return f"Delivered at {self.delivery_time.strftime('%I:%M %p')}"

        # if not delivered but left the hub
        elif self.departure_time is not None and query_time >= self.departure_time:
            return (
            f"EN ROUTE "
            f"(Expected Delivery Time: {self.delivery_time.strftime('%I:%M %p')})"
        )

        # has yet to leave hub
        else:
            return (
            f"AT HUB "
            f"(Expected Delivery Time: {self.delivery_time.strftime('%I:%M %p')})"
        )

    def __str__(self):
    # Returns package data

        # Formats departure time
        departure = (
            self.departure_time.strftime("%I:%M %p")
            if self.departure_time
            else "N/A" #if package has not left, show N/A
        )

        # Formats delivery time
        delivered = (
            self.delivery_time.strftime("%I:%M %p")
            if self.delivery_time
            else "N/A" #if package is not yet delivered, show N/A
        )

        #Returns package data
        return (
            f"Package ID: {self.package_id}\n"
            f"Address: {self.address}\n"
            f"City: {self.city}\n"
            f"State: {self.state}\n"
            f"Zip Code: {self.zip_code}\n"
            f"Deadline: {self.deadline}\n"
            f"Weight: {self.weight}\n"
            f"Note: {self.note}\n"
            f"Departure Time: {departure}\n"
            f"Delivery Time: {delivered}\n"
        )
