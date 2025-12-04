class Person:
    def __init__(self, name):
        self.name= name

    def introduce(self):
        print(f"Hi, I'm {self.name}")


class Customer(Person):
    def __init__(self, name, address):
        super().__init__(name)
        self.address = address

    def place_order(self, item):
        return
    

class Driver(Person):
    def __init__(self, name, vehicle):
        super().__init__(name)
        self.vehicle = vehicle

    def deliver(self, order):
        print(f"{self.name} is delivering {} to <customer_name> using <vehicle>")


class DeliveryOrder:
    def __init__(self, customer, item):
        self.customer = customer
        self.item = item
        self.status = "preparing"

    def assign_driver(self, driver):
        return