class Person:
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age

    def greeting(self) -> None:
        print(f"Hi, {self.name} we're glad to see you")


person = Person("Kirill", 19)
person.greeting()
