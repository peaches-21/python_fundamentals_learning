class car:
    brand = "Toyota"

    def __init__(self):
        print("init method called")
        self.model = "Corolla"
        self.year = 2020
        self.color = "Blue"

    def display_info(self):
        print("Model:", self.model, "Year:", self.year, "Color:", self.color)

    @classmethod
    def info(cls):
        print("Brand:", cls.brand)

    @staticmethod
    def general_info():
        print("Cars are a means of transportation.")    

car1 = car()
car1.display_info()
# output: Model: Corolla Year: 2020 Color: Blue
# init method called

print(car.info)
# output: Toyota    

print(car.general_info())
# output: Cars are a means of transportation.