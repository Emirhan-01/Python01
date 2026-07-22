#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str, height: float = 0.0, age: int = 0):
        self._name = name
        self._height = 0.0
        self._age = 0

        self.set_height(height)
        self.set_age(age)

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
        self, name: str, height: float, age: int, trunk_diameter: float = 0.0
    ):
        super().__init__(name, height, age)
        self._diameter = 0.0
        
        self.set_diameter(trunk_diameter)

    def produce_shade(self) -> None:
        print("[asking the oak to produce shade]")
        print(
            f"Tree {self._name} now produce a shade of "
            f"{self._height}cm long and {self._diameter}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._diameter}cm")
        self.produce_shade()
        
    
    def set_diameter(self, new_diameter: float) -> None:
        if new_diameter < 0:
            print(f"{self._name}: Error, trunk diameter can't be negative")
            print("Trunk diameter update rejected")
        else:
            self._diameter = new_diameter
            print(f"Trunk diameter updated: {self._diameter}cm")


class Vegetable(Plant):
    def __init__(
        self, name: str, height: float, age: int,
        nutritional_value: int
    ):
        super().__init__(name, height, age)
        self.harvest_season = "April"

        if nutritional_value < 0:
            self.nutritional = 0
        else:
            self.nutritional = nutritional_value

    def age(self, day: int) -> None:
        super().age(day)
        self.nutritional += day

    def grow(self, cm: float) -> None:
        super().grow(cm)
        self.nutritional += int(cm * 0.5)

    def show(self) -> None:
        super().show()
        print(
            f" Harvest season: April\n"
            f" Nutritional value: {self.nutritional}"
        )

        if (self._age < 30):
            if self._age < 30:
                i = 30 - self._age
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
    tomato = Vegetable("Tomato", 5.0, 10, 0)
    tomato.show()

    tomato.age(20)
    tomato.grow(42.7)
    tomato.show()
