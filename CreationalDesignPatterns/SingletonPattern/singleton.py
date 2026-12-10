'''
The Singleton pattern is a creational design pattern that ensures:
1. A class has only one instance throughout the application.
2. That instance is accessible globally wherever required.
'''

def singleton(cls):
    instances = {}
    def wrapper(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return wrapper

@singleton
class Logger:
    def __init__(self):
        print("I am init")
    def log(self, msg):
        print(msg)

log1 = Logger()
log2 = Logger()

print(id(log1))  # Same id
print(id(log2))  # Same id

"""Second way of creating singleton"""
class Singleton:
    _instance = None
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

a = Singleton()
b = Singleton()
print(a==b)