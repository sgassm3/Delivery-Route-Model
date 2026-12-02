from datetime import datetime
from typing import Optional


class Package:
    """Represents an SGUPS delivery package and its lifecycle timestamps."""

    DELAYED_CUTOFF = datetime.strptime("09:05 AM", "%I:%M %p")

    def __init__(
        self,
        package_id: int,
        address: str,
        city: str,
        state: str,
        zip_code: str,
        deadline: str,
        weight: str,
        note: str,
    ) -> None:
        self.package_id: int = int(package_id)
        self.address: str = address
        self.city: str = city
        self.state: str = state
        self.zip_code: str = zip_code
        self.deadline: str = deadline
        self.weight: str = weight
        self.note: str = note

        self.departure_time: Optional[datetime] = None
        self.delivery_time: Optional[datetime] = None
        self.delayed: bool = False

        self.original_address: str = address
        self.original_zip: str = zip_code
        self.corrected_address: Optional[str] = None
        self.corrected_zip: Optional[str] = None
        self.address_correction_time: Optional[datetime] = None

    def get_status_at_time(self, query_time: datetime) -> str:
        """Return the formatted delivery status of the package at query_time."""
        eta = (
            self.delivery_time.strftime("%I:%M %p")
            if self.delivery_time is not None
            else "Pending"
        )

        if self.delayed and query_time < self.DELAYED_CUTOFF:
            return f"DELAYED (Expected Delivery Time: {eta})"

        if self.delivery_time is not None and query_time >= self.delivery_time:
            return f"Delivered at {eta}"

        if self.departure_time is not None and query_time >= self.departure_time:
            return f"EN ROUTE (Expected Delivery Time: {eta})"

        return f"AT HUB (Expected Delivery Time: {eta})"

    def __str__(self) -> str:
        departure = self.departure_time.strftime("%I:%M %p") if self.departure_time else "N/A"
        delivered = self.delivery_time.strftime("%I:%M %p") if self.delivery_time else "N/A"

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
