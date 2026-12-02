import csv
from hash_table import HashTable
from package import Package


def load_packages(filename: str, hash_table: HashTable) -> None:
    """Load SGUPS package records from a CSV file into the provided HashTable."""
    with open(filename, encoding="utf-8-sig") as package_file:
        package_data = csv.reader(package_file)

        for row in package_data:
            if not row or not row[0].strip():
                continue

            package_id = int(row[0].strip())
            address = row[1].strip()
            city = row[2].strip()
            state = row[3].strip()
            zip_code = row[4].strip()
            deadline = row[5].strip()
            weight = row[6].strip()
            note = row[7].strip() if len(row) > 7 else ""

            package = Package(
                package_id=package_id,
                address=address,
                city=city,
                state=state,
                zip_code=zip_code,
                deadline=deadline,
                weight=weight,
                note=note,
            )

            if "Delayed on flight" in note:
                package.delayed = True

            hash_table.insert(package_id, package)