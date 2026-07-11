# Cash Register

A simple Python implementation of a cash register that demonstrates the fundamentals of Object-Oriented Programming (OOP). The project allows users to add items, calculate totals, apply discounts, and void the most recent transaction.

## Features

* Initialize a cash register with an optional discount.
* Add items with a specified price and quantity.
* Keep track of all items added to the register.
* Maintain a running total.
* Apply percentage discounts to the total.
* Void the most recent transaction.
* Track previous transactions.

## Project Structure

cash-register/
├── lib/
│   ├── cash_register.py
│   └── testing/
├── README.md
├── Pipfile
├── Pipfile.lock
└── pytest.ini
```

## Requirements

* Python 3.12 or later
* pytest

## Installation

1. Clone the repository:


git clone https://github.com/robert00-1/cash-register.git
```

2. Navigate into the project directory:


cd cash-register

3. Install the dependencies:


pipenv install

4. Activate the virtual environment:


pipenv shell


## Running the Tests

From the project root, run:


pytest -v

If everything is working correctly, you should see:

```
14 passed
```

## Example Usage

```python
from lib.cash_register import CashRegister

register = CashRegister(discount=10)

register.add_item("Milk", 100, 2)
register.add_item("Bread", 50)

print(register.total)

register.apply_discount()

register.void_last_transaction()

## Screenshot

/home/isaac/Screenshots/Screenshot from 2026-07-11 07-40-56.png


## Learning Objectives

This project demonstrates:

* Python classes and objects
* Constructors (`__init__`)
* Instance attributes
* Instance methods
* Lists and dictionaries
* Basic transaction management
* Automated testing with pytest

## Author

Robert Rashid
