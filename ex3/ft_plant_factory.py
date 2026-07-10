class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def show(self):
        print(f"{self.name}: {self.height}cm {self.age} days old")

    def age_one_day(self):
        self.age += 1

    def grow(self):
        amount = 0.8
        self.height += amount


garden = [
    Plant("Rose", 25.0, 30),
    Plant("Oak", 200.0, 365),
    Plant("Cactus", 5.0, 90),
    Plant("Sunflower", 80.0, 45),
    Plant("Fern", 15.0, 120)
]


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    for i in range(0, 5):
        print("Created: ", end="")
        garden[i].show()
