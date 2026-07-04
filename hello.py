print("Hello Kras!")

total = "500.2"

print(id(total))
print(type(total))

print(total * 3)


totalAmount = float(total) #camelCasing
total_amount = totalAmount * 3 #snake casing

# 1st_place = 1
place_1 = 1


age = 10
Age = 20

age = 30
print(age)


# qty = int(input("Enter quantity: ") )#default data type is string
unit_price = 5
#type casting
# print("total amount is ",qty * unit_price)

# f-string
# print(f"(fstring)total amount is {qty * unit_price}")






username = " john doe "
print(username.strip() == "john doe")
print(username.strip().title())

text = "h el l o"
print(text.replace(" ",""))

print(9//2) #floor division

print(8%2) #modulo/modulus operator
print('comparison operators')
print(f"equal: {1==2}")
print(f"not equal: {1!=2}")
print(f"greater than: {2>2}")
print(f"less than: {1<2}")
print(f"greater than or equal: {2>=2}")
print(f"less than or equal: {2<=2}")


age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")