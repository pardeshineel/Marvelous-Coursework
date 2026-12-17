from sys import getsizeof

def data_type(data):
    return type(data)

def memory_address(data):
    return id(data)

def size_of(data):
    return getsizeof(data)


