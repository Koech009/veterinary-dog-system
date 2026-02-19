from .breed import APPROVED_BREEDS


class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Name must be a string.")

        value = value.strip()

        if not 1 <= len(value) <= 25:
            raise ValueError("Name must be between 1 and 25 characters.")

        self._name = value

    @property
    def breed(self):
        return self._breed

    @breed.setter
    def breed(self, value):
        if not isinstance(value, str):
            raise TypeError("Breed must be a string.")

        if value not in APPROVED_BREEDS:
            raise ValueError(f"Breed must be one of: {APPROVED_BREEDS}")

        self._breed = value
