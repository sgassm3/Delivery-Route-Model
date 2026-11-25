import csv

# Store each address in same order as distance table
address_list = []

# Stores the distance matrix
distance_matrix = []

def load_distance_matrix(filename):
# Loads addresses and distances from the WGUPS distance Table as filename

    with open(filename, encoding="utf-8-sig") as file:

        reader = csv.reader(file)

        for row in reader:
            # if blank row skip
            if not row:
                continue
            # First column contains the address
            address = row[0].replace("\n", " ").strip()

            address_list.append(address)
            # remaining columns contain the distance
            distance_matrix.append(row[1:])

def get_address_index(address):
# Returns the index of a specified address in address_list
    for i in range(len(address_list)):
        if address in address_list[i]:
            return i

    return -1

def distance_between_addresses(address_1, address_2):
# Returns distance between two addresses
    # get index of addresses
    index_1 = get_address_index(address_1)
    index_2 = get_address_index(address_2)

    distance = distance_matrix[index_1][index_2]

    # Finds the "" in the table, then swaps the indexes to show the distance in between addresses according to the table
    if distance == "":
        distance = distance_matrix[index_2][index_1]

    # swaps string to float and returns distance
    return float(distance)
