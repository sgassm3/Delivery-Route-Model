import csv
from typing import List, Optional


class DistanceMatrix:
    """Symmetric distance matrix mapping delivery addresses to pairwise mileages."""

    def __init__(self) -> None:
        self.addresses: List[str] = []
        self.matrix: List[List[str]] = []

    @staticmethod
    def _normalize_address(text: str) -> str:
        """Collapse whitespace and standardize cardinal direction tokens."""
        replacements = {
            "South": "S",
            "North": "N",
            "East": "E",
            "West": "W",
        }
        tokens = text.split("#")[0].split()
        normalized = [replacements.get(token, token) for token in tokens]
        return " ".join(normalized)

    def load(self, filename: str) -> None:
        """Load addresses and triangular distance rows from a CSV file."""
        self.addresses.clear()
        self.matrix.clear()

        with open(filename, encoding="utf-8-sig") as file:
            reader = csv.reader(file)
            for row in reader:
                if not row:
                    continue
                address = self._normalize_address(row[0])
                self.addresses.append(address)
                self.matrix.append(row[1:])

    def get_address_index(self, address: str) -> int:
        """Return the matrix index for a matching street address, or -1 if not found."""
        normalized_query = self._normalize_address(address)
        for index, stored_address in enumerate(self.addresses):
            if normalized_query in stored_address:
                return index
        return -1

    def distance_between(self, address_1: str, address_2: str) -> float:
        """Return the symmetric mileage between two addresses."""
        index_1 = self.get_address_index(address_1)
        index_2 = self.get_address_index(address_2)

        if index_1 == -1 or index_2 == -1:
            raise ValueError(f"Address not found in distance matrix: '{address_1}' or '{address_2}'")

        raw_distance = self.matrix[index_1][index_2]
        if raw_distance == "":
            raw_distance = self.matrix[index_2][index_1]

        return float(raw_distance)


_default_matrix = DistanceMatrix()


def load_distance_matrix(filename: str) -> None:
    """Populate the default distance matrix from filename."""
    _default_matrix.load(filename)


def get_address_index(address: str) -> int:
    """Return the index of address in the default distance matrix."""
    return _default_matrix.get_address_index(address)


def distance_between_addresses(address_1: str, address_2: str) -> float:
    """Return the distance in miles between two addresses using the default matrix."""
    return _default_matrix.distance_between(address_1, address_2)
