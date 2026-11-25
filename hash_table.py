class HashTable:
    # Part A Custom hash table with bucket chaining and key-value pairs
    # key = package_id   value = Package object
    def __init__(self, initial_capacity=40):
        # Create hash table with 40 for now empty buckets

        self.table = []

        for _ in range(initial_capacity):
            self.table.append([])


    def insert(self, key, item):
    # Inserts a package into the hash table

        # get bucket list where this item will go
        bucket_index = hash(key) % len(self.table)

        bucket = self.table[bucket_index]

        # If key already exists we replace the value
        for pair in bucket:
            stored_key = pair[0]
            if stored_key == key:
                pair[1] = item
                return True

        # Insert item into bucket
        bucket.append((key, item))

        return True

    def lookup(self, key):
    #  Part B Retrieve package using key(package_id)

        # get bucket list according to the key
        bucket_index = hash(key) % len(self.table)
        bucket = self.table[bucket_index]

        # Searches and returns Package object if found
        for pair in bucket:
            stored_key = pair[0]
            if stored_key == key:
                return pair[1]

        # if nothing is found return none
        return None

    def remove(self, key):
    # Remove package from hash table

        # get bucket_list where removal will be
        bucket_index = hash(key) % len(self.table)
        bucket = self.table[bucket_index]

        # searches and removes Package object if found
        for pair in bucket:
            if pair[0] == key:
                bucket.remove(pair)
                return True # successful removal

        # if no object found return false
        return False

    def update(self, key, item):
    # Updates existing package

        return  self.insert(key, item)

    def all_packages(self):
    # Returns a list containing every package in the hash table

        # Initialize list, for now empty
        packages = []

        # adds remaining packages into list
        for bucket in self.table:
            for pair in bucket:
                packages.append(pair[1])

        return packages

    def __len__(self):
    # Returns count of total number of packages stored in hash table

        count = 0

        # Counts Package objects
        for bucket in self.table:
            count += len(bucket)

        return count

    def __str__(self):
    # Displays contents of hash table
    # *I used this for debugging*

        output = ""

        for index, bucket in enumerate(self.table):
            output += f"Bucket {index}: "

            if len(bucket) == 0:
                output += "Empty\n"
            else:
                output += f"{bucket}\n"

        return output


