# ----------------------------
# Classes & Objects
# ----------------------------

# Define a class
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.is_running = False

    def start(self):
        self.is_running = True
        print(f"{self.make} {self.model} is now running!")

    def stop(self):
        self.is_running = False
        print(f"{self.make} {self.model} has been turned off.")

    def info(self):
        print(f"Car Info → {self.year} {self.make} {self.model}, Running: {self.is_running}")

# Create objects
car1 = Car("Toyota", "Camry", 2020)
car2 = Car("Tesla", "Model 3", 2023)

# Display info
car1.info()
car2.info()

# Start and stop car1
car1.start()
car1.stop()

# Create another car object
car3 = Car("Ford", "Mustang", 2022)
car3.start()
car3.info()
