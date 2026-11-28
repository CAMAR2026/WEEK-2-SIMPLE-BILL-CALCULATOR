
# =====================================
# WEEK 2 ASSIGNMENT
# SIMPLE BILL CALCULATOR
# =====================================

# Ask the user for item price
price = float(input("Enter the price of one item: "))

# Ask the user for quantity
quantity = int(input("Enter the quantity: "))

# Calculate the total
total = price * quantity

# Display the bill summary using an f-string
print("\n========== BILL SUMMARY ==========")
print(f"{quantity} items at {price:.2f} each = {total:.2f}")
print("Thank you for shopping!")
