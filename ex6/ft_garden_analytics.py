#!/usr/bin/env python3


class Plant:
    
    class _Counter:
        def __init__(self):
            self.show_c = 0
            self.grow_c = 0
            self.age_c = 0
            self.shade_c = 0
            
    def __init__(self, name: str, height: float, age: int):
        if name == "":
            print("The name of the plant cannot be empty !!!")
        elif height < 0:
            print("The height of the plant cannot be less than 0 !!!")
        elif age < 0:
            print("The age of the plant cannot be less than 0 !!!")
        else:
            self.name = name
            self._height = height
            self._age = age
            self.counter = self._Counter()

    def age(self, day: int) -> None:
        self._age += day
        self.counter.age_c += 1

    def grow(self, cm: float) -> None:
        self._height += cm
        self.counter.grow_c += 1

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")

    @staticmethod
    def year(day: int) -> None:
        if day < 0:
            print("The day value cannot be less than 0 !!!")
        elif day > 365:
            print(f"Is {day} days more than a year? -> True")
        else:
            print(f"Is {day} days more than a year? -> False")

    @classmethod
    def generator(cls) -> None:
        produced = cls("Unknown plant", 0.0, 0)
        produced.show()
        print("[statistics for Unknown plant]")
        print(f"Stats: {produced.counter.grow_c} grow, {produced.counter.age_c} age, "
              f"{produced.counter.show_c} show")
    
    def set_height(self, new_height: float) -> None:
        if new_height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = new_height
            print(f"Height updated: {self._height}cm")

    def set_age(self, new_age: int) -> None:
        if new_age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = new_age
            print(f"Age updated: {self._age} days\n")

    def get_height(self) -> str:
        return f"{self._height}cm"

    def get_age(self) -> str:
        return f"{self._age} days old"
        

class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str,
                 bloomed: bool):
        super().__init__(name, height, age)
        self.color = color
        self._bloom = bloomed
        self.counter.show_c = 0

    def show(self) -> None:
        self.counter.show_c += 1
        super().show()
        print(f" Color: {self.color}")
        if self._bloom is False:
            print(f" {self.name} has not bloomed yet")
            print(f"[statistics for {self.name}]")
            print(f"Stats: {self.counter.grow_c} grow, {self.counter.age_c} age, "
                  f"{self.counter.show_c} show")
            print(f"[asking the {self.name} to grow and bloom]")
        else:
            print(" Rose is blooming beautifully!")
            print(f"[statistics for {self.name}]")
            print(f"Stats: {self.counter.grow_c} grow, {self.counter.age_c} age, "
                  f"{self.counter.show_c} show")

    def bloom(self) -> None:
        self._bloom = True


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int, diameter: float):
        super().__init__(name, height, age)
        self.diameter = diameter
        self.counter.show_c = 0

    def shade(self) -> None:
        self.counter.shade_c += 1
        print(f"[statics for {self.name}]")
        print(f"Stats: {self.counter.grow_c} grow, {self.counter.age_c} age, "
              f"{self.counter.show_c} show\n {self.counter.shade_c} shade")

    def show(self) -> None:
        self.counter.show_c += 1
        super().show()
        print(f" Trunk diameter: {self.diameter}cm")
        print(f"[statics for {self.name}]")
        print(f"Stats: {self.counter.grow_c} grow, {self.counter.age_c} age, "
              f"{self.counter.show_c} show\n {self.counter.shade_c} shade")
        print("[asking the oak to produce shade]")
        print(f"Tree {self.name} now produce a shade of {self._height}cm "
              f"long and {self.diameter}cm wide.")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str,
                 bloomed: bool):
        super().__init__(name, height, age, color, bloomed)
        self.seeds = 0
        self.counter.show_c = 0

    def bloom(self) -> None:
        super().bloom()
        self.seeds = 42

    def show(self) -> None:
        self.counter.show_c += 1
        super().show()
        print(f" Color: {self.color}")
        if self._bloom is False:
            print(f" {self.name} has not bloomed yet")
            print(f" Seeds: {self.seeds}")
            print(f" [make {self.name} grow, age and bloom]")
        else:
            print(f" {self.name} is blooming beutifully!")
            print(f" Seeds: {self.seeds}")
            print(f"[statistics for {self.name}]")
            print(f"Stats: {self.counter.grow_c} grow, {self.counter.age_c} age, "
                  f"{self.counter.show_c} show")


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    Plant.year(43)
    Plant.year(404)
    print("\n=== Flower")
    rose = Flower("Rose", 15.0, 10, "red", False)
    rose.show()
    rose.bloom()
    rose.grow(8)
    rose.show()
    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    oak.shade()
    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow", False)
    sunflower.show()
    sunflower.bloom()
    sunflower.grow(8.8)
    sunflower.age(6)
    sunflower.show()
    print("\n=== Anonymous")
    Plant.generator()
