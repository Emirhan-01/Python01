class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self._height = height
        self._age = age

    def show(self):
        print(f"{self.name}: {self._height}cm, {self._age} days old")

class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str, bloomed: bool):
        super().__init__(name, height, age)
        self.color = color
        self.bloom = bloomed

    def bloomm(self):
        self.bloom = True

    def flower_show(self):
        super().show()
        print(f" Color: {self.color}")
        if self.bloom == False:
            print(" Rose has not bloomed yet")
            print("[asking the rose to bloom]")
        else:
            print(" Rose is blooming beautifully!")

class Tree(Plant):
    def __init__(self, name: str, height: float, age: int, diameter: float):
        super().__init__(name, height, age)
        self.diameter = diameter

    def shade(self):
        print("[asking the oak to produce shade]")
        print(f"Tree {self.name} now produce a shade of {self._height}cm long and {self.diameter}cm wide.")

    def tree_show(self):
        super().show()
        print(f" Trunk diameter: {self.diameter}cm")
        self.shade()

class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, nutritional: int):
        super().__init__(name, height, age)
        self.nutritional = nutritional

    def age_day(self, day: int):
        self._age += day

    def grow(self, cm: float):
        self._height += cm

    def vegetable_show(self):
        super().show()
        print(f" Harvest season: April\n Nutritional value: {self.nutritional}")

        if (self._age + self.nutritional) < 30:
            if self._age < 30:
                i = 30 - self._age -self.nutritional
                print(f"[make tomato grow and age for {i} days]")

if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red", False)
    rose.flower_show()
    rose = Flower("Rose", 15.0, 10, "red", True)
    rose.flower_show()
    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.tree_show()
    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 29, 0)
    tomato.vegetable_show()
    tomato = Vegetable("Tomato", 5.0, 10, 20)
    tomato.age_day(20)
    tomato.grow(42.7)
    tomato.vegetable_show()
