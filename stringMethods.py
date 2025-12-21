lower = "no capitals"
print(lower.upper())
print(lower)

print("M".isupper())
print("l".islower())

print("(*&(*A".isupper())

print("lowercase".upper().isupper())

# .isalpha() only letters
# .isalnum() only numbers and letters
# .isdecimal() only numbers
# .isspace only spaces
# .istitle() only titlecase     "The Empire Strikes Back." - true

# .startswith() and .endswith() take an argument:
print("to infinity and beyond".startswith("to"))    # case sensitive

# .join() combines strings:
print(" and ".join(["one", "two", "three"]))    # " and " is what separates the strings
                                                # you are joining together

# .split() is the opposite of .join(). When it is used on a string, it splits
# that string and returns a list:
print("Eggs, Milk, Waffles, Bacon".split())     #spaces are removed, commas are not, because
                                                #.split() separates words by spaces

print("Eggs, Milk, Waffles, Bacon".split(","))  #.split() separates words by , because of the argument we passed in
print("Eggs, Milk, Waffles, Bacon".split(", "))

mixed_case = "A Song of Ice and Fire"
print(mixed_case.isupper())
print(mixed_case.lower())
print(mixed_case.upper())
print(mixed_case.lower())
print(mixed_case.istitle())
title_case = mixed_case.title()
print(title_case)
print(mixed_case.startswith("A"))
print(mixed_case.endswith("Fire"))
words = mixed_case.split()
print(words)
print("".join(words).isalpha())

the_string = "North Dakota"
the_string.rjust(17)
print(the_string.ljust(17, "*"))
center_plus = the_string.center(16, "+")
print(center_plus)
print(the_string.lstrip("North"))
print(center_plus.rstrip("+"))
print(center_plus.strip("+"))
print(the_string.replace("North", "South"))

vari = input("Enter a string: ")
finstring = ""
for i in range(len(vari) - 1, -1, -1):
    finstring += vari[i]

print(finstring)

def wordCounter(words):
    wordCount = 1
    for i in words:
            if i == " ":
                wordCount += 1
    return wordCount

print(wordCounter("This many words"))

name = input("Enter a name: ")
job = input("Enter a job: ")
years = input("Enter your age: ")
print("{} works as a {} and is {} years old".format(name, job, years))