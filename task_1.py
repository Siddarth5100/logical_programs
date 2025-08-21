# Question 1 – Fruit Shop Billing System
# Objective: Write a program that:
# Greets the user. Shows a list of fruits and their prices. Lets the user select a fruit and quantity.
# Calculates and shows the bill. If the fruit is not available, show an error message.
# Data to use:

fruits = ["1.apple", "2.banana", "3.orange", "4.mango"]
fruit_rates = {
    "apple": 50,
    "banana": 20, 
    "orange": 30, 
    "mango": 60
}

def greet():
    print("Good day!")
    print()

def quantity_price():
    fruit_name = input("Enter the fruit name :")
    quantity = int(input("Emete the quantity:"))
    print("Order received :", fruit_name , quantity , "nos")

def shop_billing():
    greet()
    print("Fruits available :")

    for name in fruits:
        print(name)
    print()
    print("Fruits price :")

    for fruit, price in fruit_rates.items():
        print( f"{fruit} - {price}")

    quantity_price()

    
shop_billing()






fruits = ["1.apple", "2.banana", "3.orange", "4.mango"]
fruit_rates = {
    "apple": 50,
    "banana": 20,
    "orange": 30,
    "mango": 60
}

def greet():
    print("Good day!")
    print()

def quantity_price():
    fruit_name = input("Enter the fruit name: ").lower()
    quantity = int(input("Enter the quantity: "))
    print("Order received:", fruit_name, quantity, "nos")
    return fruit_name, quantity

def shop_billing():
    greet()
    print("Fruits available:")
    for name in fruits:
        print(name)

    print("\nFruits price:")
    for fruit, price in fruit_rates.items():
        print(f"{fruit} - ₹{price}")

    fruit_name, quantity = quantity_price()

    if fruit_name in fruit_rates:
        total = quantity * fruit_rates[fruit_name]
        print("Your total bill: ₹", total)
    else:
        print("Kindly enter a valid fruit name.")

shop_billing()

