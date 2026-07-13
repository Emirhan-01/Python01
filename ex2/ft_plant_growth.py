#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.total_growth = 0.0

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self.age} days old")

    def age_one_day(self) -> None:
        self.age += 1

    def grow(self) -> None:
        amount = 0.8
        self.height += amount
        self.total_growth += amount


# Sınıf bittiği için tam olarak 2 satır boşluk bırakıldı
if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    rose = Plant("Rose", 25.0, 30)
    rose.show()

    # Döngü öncesi temiz bir akış sağlandı
    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.age_one_day()
        rose.grow()
        rose.show()

    print("Growth this week:", round(rose.total_growth, 1), "cm")
