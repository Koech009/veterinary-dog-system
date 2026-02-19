from models.dog import Dog
# Valid registration
dog1 = Dog("Max", "Beagle")

print(dog1.name)
print(dog1.breed)

# Updating name
dog1.name = "Charlie"
print(dog1.name)

try:
    dog2 = Dog("", "Beagle")
except ValueError as e:
    print(e)

try:
    dog3 = Dog("Bella", "Wolf")
except ValueError as e:
    print(e)

try:
    dog1.name = "ThisNameIsWayTooLongForTheSystem"
except ValueError as e:
    print(e)
