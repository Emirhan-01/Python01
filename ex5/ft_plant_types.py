class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self._height = height
        self._age = age

    def age_day(self, day: int) -> None:
        self._age += day

    def grow(self, cm: float) -> None:
        self._height += cm

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")


class Flower(Plant):
    def __init__(
        self, name: str, height: float, age: int, color: str,
            bloomed: bool):
        super().__init__(name, height, age)
        self.color = color
        self.bloom = bloomed

    def bloom_flower(self) -> None:
        self.bloom = True

    def flower_show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if not self.bloom:
            print(" Rose has not bloomed yet")
            print("[asking the rose to bloom]")
        else:
            print(" Rose is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int, diameter: float):
        super().__init__(name, height, age)
        self.diameter = diameter

    def shade(self) -> None:
        print("[asking the oak to produce shade]")
        print(
            f"Tree {self.name} now produce a shade of "
            f"{self._height}cm long and {self.diameter}cm wide."
        )

    def tree_show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.diameter}cm")
        self.shade()


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, nutritional: int):
        super().__init__(name, height, age)
        self.nutritional = nutritional

    def vegetable_show(self) -> None:
        super().show()
        print(
            f" Harvest season: April\n "
            f"Nutritional value: {self.nutritional}"
        )

        if (self._age + self.nutritional) < 30:
            if self._age < 30:
                i = 30 - self._age - self.nutritional
                print(f"[make tomato grow and age for {i} days]")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red", False)
    rose.flower_show()

    rose.bloom_flower()
    rose.flower_show()

    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.tree_show()

    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 29, 0)
    tomato.vegetable_show()

    tomato2 = Vegetable("Tomato", 5.0, 10, 20)
    tomato2.age_day(20)
    tomato2.grow(42.7)
    tomato2.vegetable_show()
