# try:
#     age = int(input("Enter your age:"))
#     if age <0:
#         raise ValueError ("Age cant be negative")
#     print("Your age is:",age)
# except ValueError:
#     print("Please enter a valid age") 

try:
    a = 23
    b = 2
    print(a/b)

# except ValueError :
#     print("Please enter valid integers")

except ZeroDivisionError:
    print("Can not divide by zero") 