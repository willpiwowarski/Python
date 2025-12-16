counter = 10
while counter > 0:
    print(counter)
    counter -= 1

posint = int(input("Enter a positive integer: "))
ogusernum = posint
sum = 0
while posint > 0:
    sum += posint
    posint -= 1

print(ogusernum)
print(sum)

#for a fixed number of iterations
words = "hello world"
for letter in words:
    print(letter)

var = input("Enter a string: ")
sum = 0
for numLetter in var:
   sum += 1

print(var)
print(sum)


for number in range(1, 51):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)


def factorial(fac_num):
   val = 1
   for i in range(fac_num, 1, -1):
       val *= i

   return val

print(factorial(6))