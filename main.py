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




def text_check(text):
    count = 0
    for char in text:
      if char.isupper():
         count += 1
    return count, text.upper()

user_text = input("Enter text:")

result = text_check(user_text)

print("Upper character count:", result[0])
print("Upper text:", result[1])




def camel_to_snake(text):
    result = ""

    for char in text:
        if char.isupper():
            result += "_" + char.lower()
        else:
            result += char

    return result


print(camel_to_snake("firstName"))
print(camel_to_snake("name"))
print(camel_to_snake("preferredFirstName"))
print(camel_to_snake("lastName"))








