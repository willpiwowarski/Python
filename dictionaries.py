# dictionaries are unordered unlike lists
# dictionaries have to have the same key value pairs to be equivalent, but
# they don't need to be in the same order


dictionary = {5:25, "hey":"now", 25:225, 89.9:90, "yo":0}
print(dictionary[25])
print(9 in dictionary)
print("hey" not in dictionary)

print(dictionary.keys())

for key in dictionary.keys():
    print(key)


print(dictionary.values())
for value in dictionary.values():
    print(value)

print(dictionary.items())
for key, value in dictionary.items():
    print(key, value)

print("now" in dictionary.values())

# the get method takes two arguments: the first is the key, and the second is what
# will be printed if that key is not found
print(dictionary.get(30, "30 not found"))

# dictionaries are reference type

print(len(dictionary))

ex1 = {}.fromkeys("abc", "letters")
print(ex1)

dictionary.pop("hey")
print(dictionary)

dictionary.popitem()
print(dictionary)

# .clear(), .copy(), .update()
# dictionary.clear()
print(dictionary)

newDict = dictionary.copy()
newDict[0] = "William"
print(newDict)
print(dictionary)

cityInfo = {"country": "Canada", "province": "Ontario", "city": "Toronto"}
population = {"population": 50000}
cityInfo.update(population)
print(cityInfo)

#setdefault() works so that if a key is not found in a dictionary, it adds that key and its value
computers = {"Google": "Chromebook", "Microsoft": "SurfacePro", "Apple":"MacBook"}
computers.setdefault("Lenovo","ThinkPad")

empty = dict()
print(empty)

withValues = dict(a=1, b=2, c=3)
print(withValues)