# A class implementation of the bucket data structure
class Bucket:
    # Initialize bucket here
    def __init__(self):
        self.bucket = []

    # get value from bucket
    def get(self, key):
        # Write - Your - Code
        pass

    # put value in bucket
    def update(self, key, value):
        # Write - Your - Code
        pass

    # delete value from bucket
    def remove(self, key):
        # Write - Your - Code
        pass

class DesignHashMap():
    # Use the constructor below to initialize the
    # hash map based on the keyspace
    def __init__(self):
        self.hash_map = {}


    def put(self, key, value):
        self.hash_map[key] = value


    def get(self, key):
        if key in self.hash_map:
            return self.hash_map[key]
        return -1

    def remove(self, key):
        if key in self.hash_map:
            del self.hash_map[key]
