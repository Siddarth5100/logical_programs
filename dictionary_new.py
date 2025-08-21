'''

# Program 1: Basic Dictionary Creation and Access
# Objective: Create a dictionary named student with the following keys and values:
# name: your choice of a student’s name (string), age: an integer value, courses: a list of subjects the student is enrolled in (e.g., ["Math", "Science"])
# Tasks: Print the entire dictionary.
# Print the student’s name. Print the list of courses.
# Add a new key-value pair: "grade" with a value of your choice (e.g., "A"). Print the updated dictionary.

student = {"name": "arjun",
           "age": 27,
           "courses" : ["tamil", "english","maths"],         
}

print(student)

print(student["name"])

print(student["courses"])

student["Grade"] = "A"

print(student)

'''

# Program 2: Dictionary Methods — Update and Get
# Objective:
# Use dictionary methods to update and safely access values.
# Tasks: Start with this dictionary:

employee = {
    "name": "Lisa",
    "position": "Developer",
    "salary": 70000
}

# Use the .get() method to print the employee’s "department". If it doesn’t exist, print "No department assigned".
# Use the .update() method to add "department": "IT" and "salary": 75000 (update existing salary).
# Print the updated dictionary.

print(employee.get("department"))

if "department" not in employee:
    print("No department assigned")

employee.update({"department" : "IT"})
print(employee)
employee.update({"salary":75000})
print(employee)

# Program 3: Removing and Handling Keys
# Objective: Practice removing keys and handling missing keys safely.
# Tasks: Given this dictionary:

car = {
    "brand": "Toyota",
    "model": "Camry",
    "year": 2020,
    "color": "blue"
}

# Remove the "color" key using the .pop() method and print the removed value.
# Try to remove a key "price" using .pop() with a default value "Not available" to avoid errors. Print the result.
# Print the updated dictionary.

car.pop("color")
print(car)

car.pop("price", "not avilable")
print(car)

if "price" not in car:
    print("Not available")

print(car)

# Program 4: Traversing Dictionaries
# Objective: Practice looping through dictionary keys, values, and items.
# Tasks: Given this dictionary:

fruit_prices = {
    "apple": 120,
    "banana": 60,
    "orange": 80,
    "mango": 150
}

# Print all the keys (fruit names) one by one.
# Print all the values (prices) one by one.
# Print all the key-value pairs in the format: "fruit: price".


print(fruit_prices.keys())
print(fruit_prices.values())
print(fruit_prices["apple"])
print(fruit_prices["banana"])
print(fruit_prices["orange"])
print(fruit_prices["mango"])
print(fruit_prices.items())


for name in fruit_prices:
    print(name)

for prices in fruit_prices.values():
    print(prices)

for key, val in fruit_prices.items():
    print(key, val)


# Program 5: Nested Dictionary Access and Update
# Objective: Work with nested dictionaries.
# Tasks: Given this nested dictionary representing students and their marks:

students = {
    "John": {"Math": 85, "English": 78},
    "Emma": {"Math": 92, "English": 88},
    "Sam": {"Math": 75, "English": 85}
}

# Print Emma’s Math score. Update Sam’s English score to 90. Add a new subject "Science" with marks 80 for John.
# Print the updated dictionary.

print(students["Emma"]["Math"])
students["Sam"]["English"] = 90
print(students)
students["John"]["Science"] = 80
print(students)

# Program 6: Defensive Programming with Dictionaries
# Objective: Practice handling missing keys safely.
# Tasks: You have this dictionary representing a product:

product = {
    "name": "Laptop",
    "price": 1200,
    "stock": 25
}

# Write code to print the product’s "discount" if it exists, otherwise print "No discount available". Use .get() method.
# Write code to increase the "stock" by 10 only if the "stock" key exists.
# Try to safely decrease the "warranty" period by 1 if the key exists; if not, print "Warranty info not found".

print(product.get("discount"), "Not available")

product["stock"] = 35
print(product)

print(product.get("warranty"), "Not there")


