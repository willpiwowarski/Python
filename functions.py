def functionName(parameter):
    print(parameter+2)


functionName(5)

firstString = "The number "

def functionOne(p1, p2, p3):
    print(p1 + str(p2) + p3)

functionOne(firstString, 5, " is prime.")

def hello_world_printer():
    print("Hello World!")

hello_world_printer()

def name_printer(p1):
    print(p1)

name_printer(5)

#name = input("Enter your name: ")
#name_printer(name)

#length = int(input("Enter the length: "))
#width = int(input("Enter the width: "))
#height = int(input("Enter the height: "))

def volume(l, w, h):
    return l * w * h


#print("The volume of the rectangular prism is " +
#      str(volume(length, width, height)) + " cubic feet.")

c = int(input("Enter celsius temp: "))

def farenheit(c):
    far = 1.8 * c + 32
    return round(far, 1)

farenheit(c)

print("The farenheit equivalent of " + str(c) + " is " + str(farenheit(c))
      + " degrees.")


import random
print(random.randint(1, 100))

from random import randint
print(randint(1, 1000))

from random import *
print(random())
print(randint(1,100))

from random import *
gallons = randint(10, 25)
miles = randint(200, 400)

def mpg(g, m):
    mpg = m // g
    return mpg

print(mpg(gallons, miles))
print(gallons, miles)

print(4 > 2)
print(3 < 3)

# the = sign is used for assignment
# the == sign is for comparison

print(4 > 2 and "hello" == "hello")
print(4 > 2 or "hello" == "world")
print(not 60 > 0)

veg = input("Type a vegetable: ")
if veg == "corn":
    print("Corn")
else:
    print("Woof")

grade = int(input("Type a grade: "))
if grade >= 90:
    print("A")
else:
    if grade >= 80 and grade <= 89:
        print("B")
    else:
        if grade >= 70 and grade <= 79:
            print("C")
        else:
            if grade >= 60 and grade <= 70:
                print("D")
            else:
                if grade >= 50 and grade <= 60:
                    print("F")
                else:
                    if grade >= 0:
                        print("E")

num = int(input("Enter a number: "))
if num < 0:
    print("Sorry, the number is less than or equal to zero.")
elif num == 0:
    print("The number is equal to zero.")
elif num <= 10:
    print("The number is greater than zero and less than or equal to 10.")
else:
    print("The number is greater than 10.")

import random
randnum = random.randint(1,3)
if randnum == 1:
    print("RNE: I")
elif randnum == 2:
    print("RNE: II")
else:
    print("RNE: III")