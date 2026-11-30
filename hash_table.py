from typing import Any, Iterator, List, Optional


class HashTable:
    """Custom chained hash table supporting dynamic resizing and O(1) average lookup."""

    LOAD_FACTOR_THRESHOLD = 0.75

    def __init__(self, initial_capacity: int = 40) -> None:
        if initial_capacity <= 0:
            raise ValueError("Initial capacity must be a positive integer.")
        self.table: List[List[List[Any]]] = [[] for _ in range(initial_capacity)]
        self._size: int = 0

    def _bucket_index(self, key: Any) -> int:
        return hash(key) % len(self.table)

    def _resize(self) -> None:
        """Double bucket capacity and rehash all existing entries."""
        old_buckets = self.table
        self.table = [[] for _ in range(len(old_buckets) * 2)]
        self._size = 0

        for bucket in old_buckets:
            for key, item in bucket:
                self.insert(key, item)

    def insert(self, key: Any, item: Any) -> bool:
        """Insert a key-value pair or update the value if the key already exists."""
        bucket = self.table[self._bucket_index(key)]

        for pair in bucket:
            if pair[0] == key:
                pair[1] = item
                return True

        bucket.append([key, item])
        self._size += 1

        if self._size / len(self.table) > self.LOAD_FACTOR_THRESHOLD:
            self._resize()

        return True

    def lookup(self, key: Any) -> Optional[Any]:
        """Retrieve the value associated with key, or None if not found."""
        bucket = self.table[self._bucket_index(key)]

        for stored_key, item in bucket:
            if stored_key == key:
                return item

        return None

    def remove(self, key: Any) -> bool:
        """Remove a key-value pair from the hash table. Returns True if removed."""
        bucket = self.table[self._bucket_index(key)]

        for index, pair in enumerate(bucket):
            if pair[0] == key:
                bucket.pop(index)
                self._size -= 1
                return True

        return False

    def update(self, key: Any, item: Any) -> bool:
        """Update an existing key's value or insert it if absent."""
        return self.insert(key, item)

    def all_packages(self) -> List[Any]:
        """Return a list of all stored values across all buckets."""
        return [item for bucket in self.table for _, item in bucket]

    def __contains__(self, key: Any) -> bool:
        return self.lookup(key) is not None

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[Any]:
        for bucket in self.table:
            for _, item in bucket:
                yield item

    def __str__(self) -> str:
        lines = []
        for index, bucket in enumerate(self.table):
            contents = "Empty" if not bucket else str(bucket)
            lines.append(f"Bucket {index}: {contents}")
        return "\n".join(lines)


