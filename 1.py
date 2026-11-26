class father:

    def __init__ (self,nature,haircolour):

        self.nature=nature
        self.haircolour=haircolour

    def displays(self):

        print(f"my hair colour is {self.haircolour} and my nature is {self.nature}")


class son(father):

    def __init__ (self,eyecolour,height,nature,haircolour):


        super().__init__(nature,haircolour)

        self.eyecolour=eyecolour

        self.height=height

    def shows(self):

        print(f"my eye colour is{self.eyecolour} and i am {self.height}")

        super().displays()

object1=son("blue","tall","kind","brown")

object1.shows()




