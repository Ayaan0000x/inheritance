class vehcile:


    def __init__(self,mileage,fueltype):

        self.mileage=mileage
        self.fueltype=fueltype

    def displays(self):
        print(f"the milegae pf car is {self.mileage}and it runs on {self.fueltype}")


class cars(vehcile):

    def __init__ (self,colour,fuelcapacity,mileage,fueltype):

        self.colour=colour

        self.fuelcapacity=fuelcapacity

        super(). __init__(mileage,fueltype)

    def shows(self):
        print(f"the colour of car is {self.colour}and it has a capacity of{self.fuelcapacity}")

object1=cars("green","25L","32","petrol")

object1.displays()
object1.shows()
        



