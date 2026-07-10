class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self._height = height
        self._age = age
        self.show_c = 0
        self.grow_c = 0
        self.age_c = 0
        self.shade_c = 0

    def age_day(self, day: int):
        self._age += day
        self.age_c += 1

    def grow(self, cm: float):
        self._height += cm
        self.grow_c += 1

    def show(self):
        self.show_c += 1
        print(f"{self.name}: {self._height}cm, {self._age} days old")

    @staticmethod
    def year(day: int):
        if day < 0:
            print("The day value cannot be less than 0 !!!")
        elif day > 365:
            print(f"Is {day} days more than a year? -> True")
        else:
            print(f"Is {day} days more than a year? -> False")

    @classmethod
    def generator(cls):
        produced = cls("Unknown plant", 0.0, 0)
        produced.show()
        print("[statistics for Unknown plant]")
        print(f"Stats: {produced.grow_c} grow, {produced.age_c} age, "
              f"{produced.show_c} show")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str,
                 bloomed: bool):
        super().__init__(name, height, age)
        self.color = color
        self.bloom = bloomed
        self.f_show = 0

    def flower_show(self):
        self.f_show += 1
        super().show()
        print(f" Color: {self.color}")
        if self.bloom is False:
            print(f" {self.name} has not bloomed yet")
            print(f"[statistics for {self.name}]")
            print(f"Stats: {self.grow_c} grow, {self.age_c} age, "
                  f"{self.f_show} show")
            print(f"[asking the {self.name} to grow and bloom]")
        else:
            print(" Rose is blooming beautifully!")
            print(f"[statistics for {self.name}]")
            print(f"Stats: {self.grow_c} grow, {self.age_c} age, "
                  f"{self.f_show} show")

    def bloomm(self):
        self.bloom = True


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int, diameter: float):
        super().__init__(name, height, age)
        self.diameter = diameter
        self.t_show = 0

    def shade(self):
        self.shade_c += 1
        print(f"[statics for {self.name}]")
        print(f"Stats: {self.grow_c} grow, {self.age_c} age, "
              f"{self.t_show} show\n {self.shade_c} shade")

    def tree_show(self):
        self.t_show += 1
        super().show()
        print(f" Trunk diameter: {self.diameter}cm")
        print(f"[statics for {self.name}]")
        print(f"Stats: {self.grow_c} grow, {self.age_c} age, "
              f"{self.t_show} show\n {self.shade_c} shade")
        print("[asking the oak to produce shade]")
        print(f"Tree {self.name} now produce a shade of {self._height}cm "
              f"long and {self.diameter}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, nutritional: int):
        super().__init__(name, height, age)
        self.nutritional = nutritional
        self.v_show = 0

    def vegetable_show(self):
        self.v_show += 1
        super().show()
        print(" Harvest season: April")
        print(f"Nutritional value: {self.nutritional}")
        print(f"Stats: {self.grow_c} grow, {self.age_c} age, "
              f"{self.v_show} show")

        if (self._age + self.nutritional) < 30:
            if self._age < 30:
                i = 30 - self._age - self.nutritional
                print(f"[make tomato grow and age for {i} days]")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str,
                 bloomed: bool):
        super().__init__(name, height, age, color, bloomed)
        self.seeds = 0
        self.s_show = 0

    def bloome(self):
        super().bloomm()
        self.seeds = 42

    def seed_show(self):
        self.s_show += 1
        super().show()
        print(f" Color: {self.color}")
        if self.bloom is False:
            print(f" {self.name} has not bloomed yet")
            print(f" [make {self.name} grow, age and bloom]")
            print(f" Seeds: {self.seeds}")
        else:
            print(f" {self.name} is blooming beutifully!")
            print(f" Seeds: {self.seeds}")
            print(f"[statistics for {self.name}]")
            print(f"Stats: {self.grow_c} grow, {self.age_c} age, "
                  f"{self.s_show} show")


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    Plant.year(43)
    Plant.year(404)
    print("\n=== Flower")
    rose = Flower("Rose", 15.0, 10, "red", False)
    rose.flower_show()
    rose.bloomm()
    rose.grow(8)
    rose.flower_show()
    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.tree_show()
    oak.shade()
    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow", False)
    sunflower.seed_show()
    sunflower.bloome()
    sunflower.grow(8.8)
    sunflower.age_day(6)
    sunflower.seed_show()
    print("\n=== Anonymous")
    Plant.generator()
