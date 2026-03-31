#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        # Validate discount
        if isinstance(discount, int) and 0 <= discount <= 100:
            self.discount = discount
        else:
            print("Not valid discount")
            self.discount = 0

        self.total = 0
        self.items = []
        self.previous_transactions = []

    def add_item(self, item, price, quantity=1):
        """Add item(s) to register"""
        self.total += price * quantity

        # Add items (including multiples)
        for _ in range(quantity):
            self.items.append(item)

        # Track transaction
        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity
        })

    def apply_discount(self):
        """Apply discount to total"""
        if not self.previous_transactions or self.discount == 0:
            print("There is no discount to apply.")
            return

        # Apply discount
        self.total = self.total * (1 - self.discount / 100)

        # Print expected message
        print(f"After the discount, the total comes to ${int(self.total)}.")

    def void_last_transaction(self):
        """Remove last transaction"""
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        last = self.previous_transactions.pop()
        item = last["item"]
        price = last["price"]
        quantity = last["quantity"]

        # Update total
        self.total -= price * quantity

        # Remove items
        for _ in range(quantity):
            if item in self.items:
                self.items.remove(item)