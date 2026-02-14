class Car:
    """
    Task 1
    - Define a class named Car with attributes: make, model, year
    - Initialize these attributes in the __init__ method
    - Add a method named describe_car() that prints information about the car as "Year Make Model"
    """
    #Answer to Task 1
    def __init__(self, make, model, year):     #Initialize attributes
        self.make = make
        self.model = model
        self.year = year

    def describe_car(self):                    #Provide clearer output format
        print(f"Car Information")
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")

# Task 2
# Create an instance of the Car class with the following attributes and call describe_car method:
# - Make: Toyota, Model: Corolla, Year: 2020
#Answer to Task 2
my_car = Car("Toyota", "Corolla",2020) #Pass in make & model as string
my_car.describe_car()
#Expected output
#Car Information
#Make: Toyota
#Model: Corolla
#Year: 2020