from datetime import datetime, timedelta
from typing import List


class Truck:
    """Represents an SGUPS delivery vehicle tracking route state, time, and mileage."""

    HUB_ADDRESS = "4001 South 700 East"
    AVERAGE_SPEED_MPH = 18.0
    MAX_CAPACITY = 16

    def __init__(self, packages: List[int], departure_time: datetime) -> None:
        if len(packages) > self.MAX_CAPACITY:
            raise ValueError(f"Truck manifest exceeds max capacity of {self.MAX_CAPACITY} packages.")

        self.packages: List[int] = packages.copy()
        self.departure_time: datetime = departure_time
        self.time: datetime = departure_time
        self.location: str = self.HUB_ADDRESS
        self.mileage: float = 0.0
        self.capacity: int = self.MAX_CAPACITY

    def travel(self, distance: float) -> None:
        """Advance truck mileage and clock based on distance traveled at 18 MPH."""
        self.mileage += distance
        travel_hours = distance / self.AVERAGE_SPEED_MPH
        self.time += timedelta(hours=travel_hours)

    def package_count(self) -> int:
        """Return the number of undelivered packages currently on the truck."""
        return len(self.packages)

    def __str__(self) -> str:
        return (
            f"Location: {self.location}\n"
            f"Departure Time: {self.departure_time}\n"
            f"Current Time: {self.time}\n"
            f"Mileage: {self.mileage:.2f}\n"
            f"Packages: {self.packages}"
        )