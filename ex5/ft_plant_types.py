#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = 0.0
        self._age = 0

        self.set_height(height)
        self.set_age(age)

    def age(self) -> None:
        self._age += 1

    def grow(self) -> None:
        self._height = round(self._height + 0.8, 2)

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")

    def set_height(self, new_height: float) -> None:
        if new_height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = new_height

    def set_age(self, new_age: int) -> None:
        if new_age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = new_age

    def get_height(self) -> str:
        return f"{self._height}cm"

    def get_age(self) -> str:
        return f"{self._age} days old"


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str
                 ) -> None:
        super().__init__(name, height, age)
        self.color = color
        self._bloom = False

    def bloom(self) -> None:
        self._bloom = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if not self._bloom:
            print(f" {self._name} has not bloomed yet")
        else:
            print(f" {self._name} is blooming beautifully!")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float = 0.0
         ) -> None:
        super().__init__(name, height, age)
        self._diameter: float = 0.0

        self.set_diameter(trunk_diameter)

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._height:.1f}cm long and {self._diameter:.1f}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._diameter}cm")

    def set_diameter(self, new_diameter: float) -> None:
        if new_diameter < 0:
            print(f"{self._name}: Error, trunk diameter can't be negative")
            print("Trunk diameter update rejected")
        else:
            self._diameter = new_diameter


class Vegetable(Plant):
    def __init__(
        self, name: str, height: float, age: int,
        nutritional_value: float
    ) -> None:
        super().__init__(name, height, age)
        self.harvest_season = "April"

        if nutritional_value < 0:
            self.nutritional = 0.0
        else:
            self.nutritional = nutritional_value

    def age(self) -> None:
        super().age()
        self.nutritional += 0.9

    def grow(self) -> None:
        super().grow()
        self.nutritional += 0.1

    def show(self) -> None:
        super().show()
        print(
            f" Harvest season: {self.harvest_season}\n"
            f" Nutritional value: {round(self.nutritional)}"
        )


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()

    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, 0)
    tomato.show()

    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.age()
        tomato.grow()

    tomato.show()
