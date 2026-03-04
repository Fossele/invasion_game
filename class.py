 
class Car():
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_description(self):
        print(f"{self.year} {self.year} {self.model}")

    def read_odometer(self):
        print(f"The car has an odometer of {self.odometer_reading} miles")

    def update_odometer(self, mileage):
        self.odometer_reading = mileage

my_new_car = Car("audi", 23, 2022)
my_new_car.read_odometer()
my_new_car.odometer_reading = 23
my_new_car.read_odometer()
my_new_car.update_odometer(60)
my_new_car.read_odometer()


class ElectricCar(Car):
    def __init__(self, make, model, year):
        super().__init__(make, model, year)
        self.battery_size =300

    def describe_battery(self):
         """Print a statement describing the battery size."""
         print(f"This car has a {self.battery_size}-kWh battery.")

my_leaf = ElectricCar("hennesy", "A02",1378)
my_leaf.describe_battery()