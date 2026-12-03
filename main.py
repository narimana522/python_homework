numbers = {}

for i in range(1,10):
 numbers[i] = i**2
 print(numbers)

fruit_dict = {}

while True:
 fruit = input("Enter your favorite fruit:")
 
 if fruit == "stop":
  break

 if fruit in fruit_dict:
  fruit_dict[fruit] += 1

 else:
  fruit_dict[fruit] = 1


print(fruit_dict)
