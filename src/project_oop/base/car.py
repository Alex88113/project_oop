class Car:
    def __init__(self, brand: str, model: str, year: int) -> None:
        self.brand = brand
        self.model = model
        self.year = year
        
    def display_info(self) -> None:
        print(f"Brand: {self.brand} | Model: {self.model} | Year: {self.year}")


car = Car("BMW", "X5", 2000)
print(f"Brand: {car.brand}")
print(f"Model: {car.model}")
print(f"Year of manufacture: {car.year}")

car.display_info()
