#!/usr/bin/env python3


class Plant:
    def __init__(self) -> None:
        self.name: str = ""
        self.height: float = 0.0
        self.age: int = 0

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm {self.age} days old")


rose = Plant()
sunflower = Plant()
cactus = Plant()

rose.name = "Rose"
rose.height = 25.0
rose.age = 30

sunflower.name = "Sunflower"
sunflower.height = 80.0
sunflower.age = 45

cactus.name = "Cactus"
cactus.height = 15.0
cactus.age = 120


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    rose.show()
    sunflower.show()
    cactus.show()
