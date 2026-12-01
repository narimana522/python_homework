int_list = [10, 20, 30, 40, 50]

print(f"0 + {int_list[0]} = {int_list[0]}")
print(f"{int_list[0]} + {int_list[1]} = {int_list[0] + int_list[1]}")
print(f"{int_list[0] + int_list[1]} + {int_list[2]} = {int_list[0] + int_list[1] + int_list[2]}")
print(f"{int_list[0] + int_list[1] + int_list[2]} + {int_list[3]} = {int_list[0] + int_list[1] + int_list[2] + int_list[3]}")

total = int_list[0] + int_list[1] + int_list[2] + int_list[3] + int_list[4]

print("Total:", total)

average = total / 5

print("Average:", average)



mylist = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]

unique = []

for i in mylist:
    if i not in unique:
        unique.append(i)

print(unique)


import random

mylist = []

for i in range(20):
    num = random.randint(-50, 50)
    mylist.append(num)

evenlist = []

for i in mylist:
    if i % 2 == 0:
        evenlist.append(i)

print("First list:", mylist)
print("Even numbers list:", evenlist)



persons = [
    ('Kelly', 'Simpson', 26),
    ('Erika', 'Stephens', 24),
    ('Cheryl', 'Dunn', 30),
    ('Amy', 'Larsen', 49),
    ('Christine', 'Gordon', 23),
    ('Monica', 'Huff', 38),
    ('David', 'Nixon', 36),
    ('Cindy', 'Escobar', 41),
    ('Cindy', 'White', 33),
    ('Joel', 'Hall', 43),
    ('Steven', 'Winters', 28),
    ('Alex', 'Cole', 68),
    ('Alex', 'Smith', 32),
    ('Alex', 'White', 42),
    ('Brittany', 'Thompson', 18),
    ('Ernest', 'Young', 43),
    ('Traci', 'Wells', 38),
    ('Andrew', 'Flores', 61),
    ('Christopher', 'Lewis', 29),
    ('Kevin', 'Willis', 57),
    ('Kayla', 'Lucas', 28),
    ('Michelle', 'Rush', 43),
    ('Thomas', 'Mason', 37)
]

while True:
    name = input("Enter name:")

    if name == "stop":
        break

    name_found = False

    for person in persons:
        if person[0] == name:
            name_found = True
            break

    if name_found:
        surname = input("Enter surname:")

        if surname == "stop":
            break

        surname_found = False

        for person in persons:
            if person[0] == name and person[1] == surname:
                print("Age:", person[2])
                surname_found = True
                break

        if not surname_found:
            print("Surname not found!")

    else:
        print("Name not found!")











