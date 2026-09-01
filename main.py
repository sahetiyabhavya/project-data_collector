print("WELCOME to the teractive Personal DAta Collector")

name = str(input("Enter Your Name: "))
age = int(input("Enter Your Age: "))
hight= float(input("Enter Your Hight: "))
number = int(input("Enter Your Favourite Number: "))

print("Thank You! Here is information we Collcted: ")

print(f"name: {name}, Type: {type(name)}, Memory Address: {id(name)}")
print(f"name: {age}, Type: {type(age)}, Memory Address: {id(age)}")
print(f"name: {hight}, Type: {type(hight)}, Memory Address: {id(hight)}")
print(f"name: {number}, Type: {type(number)}, Memory Address: {id(number)}")

c_year =2026
birth_year = c_year - age

print("\n")

print(f"your Birth Year is {birth_year}(Its Based on Your Age {age})")


print("\n", "Thank You! For using Personal Data Collector")
