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
        
    def bloom(self):
        self.bloom = True
        
    def flower_show(self):
        print("=== Flower")
        super().show()
        print(f" Color: {self.color}")
        if self.bloom == False:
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
        print("=== Tree")
        super().show()
        print(f" Trunk diameter: {self.diameter}cm")
        self.shade()

class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, nutritional: int):
        super().__init__(name, height, age)
        self.nutritional = nutritional
        
    def vegetable_show(self):
        print("=== Vegetable")
        i = (30 - self._age) - self.nutritional
        j = self._age + self.nutritional
        super().show()
        print(f" Harvest season: April\n Nutritional value: {self.nutritional}")
        if self._age >= 0 and self._age < 30 and (j < 30):
            print(f"[make tomato grow and age for {i} days]")
        elif j >= 30:
            self._age = j
            super().show()
            print(f" Harvest season: April\n Nutritional value: {self.nutritional}")
            
            
if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    tomato = Vegetable("Tomato", 5.0, 10, 2)
    tomato.vegetable_show()
    