class Rectangle:
    def __init__(
        self,
        length: float | int, 
        width: float | int
        ) -> None:
        self.length = length
        self.width = width
        
    @property
    def length(self) -> float:
        return float(self._length)
    
    @length.setter
    def length(self, length: float | int) -> None:
        if not isinstance(length, (float, int)):
            raise TypeError("The length of the incorrect type")
        if length < 0:
            raise ValueError("The length value cannot be negative")
        self._length = float(length)
    
    @property
    def width(self) -> float:
        return float(self._width)
    
    @width.setter
    def width(self, width: float | int) -> None:
        if not isinstance(width, (float, int)):
            raise TypeError("The width of the incorrect type")
        if width < 0:
            raise ValueError("The width value cannot be negative")
        self._width = float(width)
    
    def calculate_area(self) -> float:
        return float(self.length * self.width)

    def calculate_perimeter(self) -> float:
        return float(2 * (self.length + self.width))

    def display_info(self) -> None:
        print(f"The area of a rectangle = {self.calculate_area()} см.")
        print(f"The perimeter of a rectangle = {self.calculate_perimeter()} см.")


def created_rectangle() -> None:
    try:
        react = Rectangle(10.0, 43.4)
        print(react.calculate_area())
        react.display_info()
    except TypeError as error:
        print(f"Arguments of the wrong type were passed\nType error: {type(error)} | The details: {error}")
        return None
    except ValueError as error:
        print(f"Incorrect values have been passed\nType error: {type(error)} | The details: {error}")
        return None
    except Exception as error:
        print(f"An unexpected error occurred durning program execution\nType error: {type(error)} | The details: {error}")
        return None
    
def main() -> None:
    created_rectangle()
    
if __name__ == "__main__":
    main()
