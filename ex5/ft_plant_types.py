#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str, height: float, age: int):
        self._name = name
        self._height = height
        self._age = age

    def age(self, day: int) -> None:
        self._age += day

    def grow(self, cm: float) -> None:
        self._height += cm

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")

    def set_height(self, new_height: float) -> None:
        if new_height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = new_height
            print(f"Height updated: {self._height}cm")

    def set_age(self, new_age: int) -> None:
        if new_age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = new_age
            print(f"Age updated: {self._age} days\n")

    def get_height(self) -> str:
        return f"{self._height}cm"

    def get_age(self) -> str:
        return f"{self._age} days old"


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str):
        super().__init__(name, height, age)
        self.color = color
        self._bloom = False

    def bloom(self) -> None:
        self._bloom = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if not self._bloom:
            print(" Rose has not bloomed yet")
            print("[asking the rose to bloom]")
        else:
            print(" Rose is blooming beautifully!")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ):
        super().__init__(name, height, age)
        self.diameter = trunk_diameter

    def produce_shade(self) -> None:
        print("[asking the oak to produce shade]")
        print(
            f"Tree {self._name} now produce a shade of "
            f"{self._height}cm long and {self.diameter}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.diameter}cm")
        self.produce_shade()


class Vegetable(Plant):
    def __init__(
        self, name: str, height: float, age: int,
        nutritional_value: int = 0
    ):
        super().__init__(name, height, age)
        self.harvest_season = "April"

        if nutritional_value < 0:
            self.nutritional = 0
        else:
            self.nutritional = nutritional_value

    def age(self, day: int) -> None:
        super().age(day)
        self.nutritional += day * 2

    def grow(self, cm: float) -> None:
        super().grow(cm)
        self.nutritional += int(cm * 1.5)

    def show(self) -> None:
        super().show()
        print(
            f" Harvest season: April\n"
            f" Nutritional value: {self.nutritional}"
        )

        if (self._age + self.nutritional) < 30:
            if self._age < 30:
                i = 30 - self._age - self.nutritional
                print(f"[make tomato grow and age for {i} days]")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()

    rose.bloom()
    rose.show()

    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()

    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 29, 0)
    tomato.show()

    tomato2 = Vegetable("Tomato", 5.0, 10, 20)
    tomato2.age(20)
    tomato2.grow(42.7)
    tomato2.show()
