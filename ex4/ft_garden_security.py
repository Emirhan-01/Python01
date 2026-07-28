#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0

        self.set_height(height)
        self.set_age(age)

    def show(self) -> str:
        return f"{self.name}: {self._height}cm, {self._age} days old"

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


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print(f"Plant created: {rose.show()}\n")
    rose.set_height(25)
    rose.set_age(30)
    rose.set_height(-1)
    rose.set_age(-1)
    print(f"\nCurrent state: {rose.show()}")
