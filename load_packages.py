import csv
from package import Package

def load_packages(filename, hash_table):
    # Loads package data from WGUPS_Package_File as filename
    with open(filename, encoding="utf-8-sig") as package_file:
        package_data = csv.reader(package_file)

        # stores package data into package_data
        for row in package_data:

            # Skipping blank rows
            if  len(row) == 0:
                continue

            # Skip rows with no package_id
            if row[0].strip() == '':
                continue

            # Assigns each package data attribute with correct row
            package_id = int(row[0])
            address = row[1]
            city = row[2]
            state = row[3]
            zip_code = row[4]
            deadline = row[5]
            weight = row[6]
            note = row[7]

            # create Package object data value
            package = Package(package_id, address, city, state, zip_code, deadline, weight, note)

            # delayed packages 
            if "Delayed on flight" in note:
                package.delayed = True

            # Stores Package object into hashtable with the key(package_id)
            hash_table.insert(package_id, package)