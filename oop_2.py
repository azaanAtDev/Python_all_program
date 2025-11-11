# Step 1: Make Class
class Car:
# step 2 make__int__ (this run w hen we create the car)
    def __init__(self,brand,colour,model,year):
        self.brand=brand
        self.colour=colour
        self.model=model
        self.year=year
        self.is_running=False

    # step 3    # Start the car 
        
    def start(self):
        if self.is_running:
            print(f"THe { self.brand}  is already running ")
        else:
            self.is_running = True
            print(f"THE { self.brand}  Start Vroom Vrom ! ")

    #  step 4 stop the car 
    def stop(self):
        if self.is_running:
            self.is_running=False
            print(f"THe{self.brand} Enjine is Off ")
        else:
            print(f"The {self.brand} Enjine is Already off ")

            # step 5 
            # Drive the car
    def drive(self,distance):
        if self.is_running:
            print(f"drive{ distance} miles ")
        else:
            print(f"Start the { self.brand} first before the driving ")


            # step 6 __Str__

    def __str__(self):
        return f" {self.year} {self.colour}{self.brand}{self.model}"

my_car=Car("  Corrola" , "  Black " ," Toyota " , 2022 )
your_car=Car("  GWM" , "  White " , " haval " , 2024 )


print(my_car)
print(your_car)

my_car.start()
my_car.drive(10)
my_car.stop()

your_car.drive(5)
your_car.start()
your_car.stop()
