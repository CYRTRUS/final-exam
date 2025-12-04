class Person:
    def __init__(self, name):
        self.name= name

    def introduce(self):
        print(f"Hi, I'm {self.name}.")


class Customer(Person):
    def __init__(self, name, address):
        super().__init__(name)
        self.address = address
        self.order_detail = None

    def place_order(self, item):
        order_detail = DeliveryOrder(self.name, item)
        self.order_detail = order_detail
        order_detail.assign_driver(driver_1)
        order_detail.summary()


class Driver(Person):
    def __init__(self, name, vehicle):
        super().__init__(name)
        self.vehicle = vehicle

    def deliver(self, order):
        # order is a object
        driver_name = order.driver.name
        item_name = order.item
        customer_name = order.customer
        driver_vehicle = order.driver.vehicle
        print(f"{driver_name} is delivering {item_name} to {customer_name} using {driver_vehicle}.")
        order.status = "delivered"


class DeliveryOrder:
    def __init__(self, customer, item):
        self.customer = customer
        self.item = item
        self.status = "preparing"
        self.driver = None

    def assign_driver(self, driver):
        # object driver
        self.driver = driver
    
    def summary(self):
        print("Order Summary:")
        print(f"Item: {self.item}")
        print(f"Customer: {self.customer}")
        print(f"Status: {self.status}")
        print(f"Driver: {self.driver.name}")

#Create object
customer_1 = Customer("Alice", "Alice_home")
customer_2 = Customer("Bob", "Bob_home")

driver_1 = Driver("David", "motorcycle")

# Ordering and Delivering
customer_1.introduce()
customer_2.introduce()
driver_1.introduce()
print()
customer_1.place_order("Laptop")
print()
customer_2.place_order("Headphones")
print()
driver_1.deliver(customer_1.order_detail)
driver_1.deliver(customer_2.order_detail)
print()
print("Final Status:")
order_1 = customer_1.order_detail
order_2 = customer_2.order_detail
print(f"Order for {order_1.item} → {order_1.status}")
print(f"Order for {order_2.item} → {order_2.status}")
