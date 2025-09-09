# smartphone.py

class Device:
    """Parent class representing a generic device."""
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"Device: {self.brand} {self.model}"


class Smartphone(Device):   # Inherits from Device
    """Child class representing a Smartphone."""
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Call parent constructor
        self.storage = storage
        self.battery = battery

    def make_call(self, number):
        return f"📞 Calling {number} from {self.brand} {self.model}..."

    def charge(self):
        return f"🔋 Charging {self.brand} {self.model}..."


# Example usage
if __name__ == "__main__":
    phone1 = Smartphone("Samsung", "Galaxy S23", "256GB", "4500mAh")
    print(phone1.info())
    print(phone1.make_call("123-456-789"))
    print(phone1.charge())
