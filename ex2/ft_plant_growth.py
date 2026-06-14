class Plant:
	def __init__(self, name: str, height: int, age: int):
		self.name = name
		self.height = height
		self.age = age
		self.total_growth = 0.0

	def show(self):
		print(f"{self.name}: {round(self.height, 1)}cm, {self.age} days old")

	def age_one_day(self):
		self.age += 1

	def grow(self):
		amount = 0.8
		self.height += amount
		self.total_growth += amount

if __name__ == "__main__":
	print("=== Garden Plant Registry ===")
	rose = Plant("Rose", 25.0, 30)
	rose.show()

	for day in range(1, 8):
		print(f"=== Day {day} ===")
		rose.age_one_day()
		rose.grow()
		rose.show()

	print("Growth this week:", round(rose.total_growth, 1), "cm")

