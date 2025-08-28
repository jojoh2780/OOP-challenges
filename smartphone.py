# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"{self.brand} {self.model}"

# Child class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)  # call parent constructor
        self.os = os
        self.storage = storage

    # Method (behavior)
    def call(self, number):
        print(f"📞 Calling {number} from {self.brand} {self.model}...")

    def info(self):
        # Polymorphism: override parent's method
        return f"{self.brand} {self.model} | OS: {self.os} | Storage: {self.storage}GB"

# Create objects
phone1 = Smartphone("Apple", "iPhone 15", "iOS", 256)
phone2 = Smartphone("Samsung", "Galaxy S24", "Android", 512)

print(phone1.info())  
print(phone2.info())

phone1.call("0722000000")
