from models.dog import Dog


def test_valid_dog():
    dog = Dog("Max", "Beagle")
    assert dog.name == "Max"
    assert dog.breed == "Beagle"


def test_invalid_name():
    try:
        Dog("", "Beagle")
        assert False
    except ValueError:
        assert True
