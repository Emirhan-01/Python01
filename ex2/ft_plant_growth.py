#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.plant_age = age
        self.total_growth = 0.0

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, "
              f" {self.plant_age} days old")

    def age(self) -> None:
        self.plant_age += 1

    def grow(self) -> None:
        amount = 0.8
        self.height += amount
        self.total_growth += amount


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25.0, 30)
    rose.show()

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.age()
        rose.grow()
        rose.show()

    print("Growth this week:", round(rose.total_growth, 1), "cm")
