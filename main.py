products = [
    {"cola": {
        "price": 1.5,
        "quantity": 10
    }},
    {"fanta": {
        "price": 2.5,
        "quantity": 5
    }},
    {"snickers": {
        "price": 3.5,
        "quantity": 12
    }},
    {"water": {
        "price": 4.5,
        "quantity": 8
    }},
    {"beer": {
        "price": 6.5,
        "quantity": 5
    }}
]



for product in products:
    for name in product:
        print(name)


total = 0

for product in products:
    for name, details in product.items():
        price = details["price"]
        quantity = details["quantity"]

        total += price * quantity

print("Total:", total)






def text_check(text):
   
    count = 0
    
    for char in text:
      if char.isupper():
         count += 1

    uppercase_text = text.upper()

    return count, uppercase_text

user_text = input("Enter text:")

result = text_check(user_text)

print("Uppercase character count:", result[0])
print("Uppercase name:", result[1])





def camel_to_snake(text):
    result = ""

    for ch in text:
        if ch.isupper():
            result += "_" + ch.lower()
        else:
            result += ch

    return result


print(camel_to_snake("firstName"))
print(camel_to_snake("preferredFirstName"))
print(camel_to_snake("name"))
print(camel_to_snake("lastName"))













