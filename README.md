# 🐶 Veterinary Dog Registration System

A simple Python-based veterinary clinic system that validates and registers dogs using object-oriented programming and property decorators.

---

## 📌 Features

- Dog name validation (1–25 characters)
- Breed validation from approved list
- Encapsulation using `@property`
- Modular project structure
- Unit testing with pytest

---

## 🏗 Project Structure

```
veterinary-dog-system/
│
├── main.py
├── models/
│   ├── __init__.py
│   ├── dog.py
│   └── breed.py
├── tests/
│   └── test_dog.py
├── .gitignore
└── README.md
```

---

## 🧠 Concepts Demonstrated

- OOP in Python
- Encapsulation
- Property decorators (`@property`, `@setter`)
- Package structure
- Relative imports
- Unit testing with pytest
- Git version control practices

---

## 🐕 Dog Validation Rules

### Name:

- Must be a string
- Must be between 1 and 25 characters
- Whitespace is stripped automatically

### Breed:

- Must be a string
- Must be one of the approved breeds

---

## ▶️ How to Run

From the project root:

```bash
python main.py
```

---

## 🧪 Running Tests

```bash
python -m pytest
```

or

```bash
pytest
```

---

## 🚀 Future Improvements

- Add database integration
- Add CLI interface
- Convert into REST API (FastAPI)
- Add logging system
- Add Dog registry class
