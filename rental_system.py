class Vehicle:
    def __init__(self, vehicle_no, brand):
        self.vehicle_no = vehicle_no
        self.brand = brand

    def display_details(self):
        print("Vehicle Number:", self.vehicle_no)
        print("Brand:", self.brand)


class Car(Vehicle):
    def __init__(self, vehicle_no, brand, seatno):
        super().__init__(vehicle_no, brand)
        self.seatno = seatno

    def calc_rent(self, days):
        if self.seatno == 4:
            daily_rate = 2000
        elif self.seatno == 5:
            daily_rate = 2500
        elif self.seatno == 6:
            daily_rate = 3000
        else:
            return "Invalid seat number. Available options: 4, 5, 6"

        return daily_rate * days

    def display_details(self):
        super().display_details()
        print("Number of Seats:", self.seatno)


class Bike(Vehicle):
    def __init__(self, vehicle_no, brand, milage):
        super().__init__(vehicle_no, brand)
        self.milage = milage

    def calc_rent(self, days):
        if self.milage == 50:
            daily_rate = 1000
        elif self.milage == 100:
            daily_rate = 1500
        elif self.milage == 150:
            daily_rate = 2000
        else:
            return "Invalid mileage. Available options: 50, 100, 150"

        return daily_rate * days

    def display_details(self):
        super().display_details()
        print("Mileage:", self.milage)


#------------------------------------------------------------------------

cars = [
    Car("KA01", "Toyota", 4),
    Car("KA02", "Honda", 5),
    Car("KA03", "Maruti", 6)
]

bikes = [
    Bike("KA04", "Yamaha", 50),
    Bike("KA05", "Honda", 100),
    Bike("KA06", "Royal Enfield", 150)
]


print(" VEHICLE RENTAL SYSTEM ")

while True:

    print("1. Rent a Car")
    print("2. Rent a Bike")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        print("\n Available Cars:")

        for i in range(len(cars)):
            car = cars[i]
            print(i + 1, car.brand, "-", car.seatno, "seats", "-", car.vehicle_no)
        
        selection = int(input("Select a car: "))

        if selection < 1 or selection > len(cars):
            print("Invalid car selection.")
            continue

        selected_car = cars[selection - 1]

        print("\n Selected Car ")
        selected_car.display_details()

        days = int(input("Enter rental days: "))

        while days <= 0:
            print("Rental days must be greater than 0.")
            days = int(input("Enter rental days: "))

        rent = selected_car.calc_rent(days)

        print("Total Car Rental:", rent)


    elif choice == "2":

        print("\n Available Bikes:")

        for i in range(len(bikes)):
            bike = bikes[i]
            print(i + 1, bike.brand, "-", bike.milage, "km/l", "-", bike.vehicle_no)
           

        selection = int(input("Select a bike: "))

        if selection < 1 or selection > len(bikes):
            print("Invalid bike selection.")
            continue

        selected_bike = bikes[selection - 1]

        print("\n Selected Bike: ")
        selected_bike.display_details()

        days = int(input("Enter rental days: "))

        while days <= 0:
            print("Rental days must be greater than 0.")
            days = int(input("Enter rental days: "))

        rent = selected_bike.calc_rent(days)

        print("Total Bike Rental:", rent)


    elif choice == "3":

        print("Thank you for using the Vehicle Rental System.")
        break


    else:
        print("Invalid choice. Please select 1, 2, or 3.")