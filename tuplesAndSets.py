# tuples differ from lists in that they are enclosed with parentheses, not square brackets,
# and they are immutable (passed by value)
tuple1 = (1, 2, 3)
print(tuple1)
tuple2 = tuple("abcedf")
print(tuple2)
tuple3 = tuple([1, 2, 3, 4.5])
print(tuple3)

# indexing and slicing works the same with tuples as it does with lists
# tuples are useful when you have a collection of data that you know you will not
# want changed later in the program (tuples also take up less data)

# sets differ from lists in that they cannot have duplicate values in them, and
# the items they contain are unordered
set1 = {1, 2, 3}
set2 = set({"a", "b", "c"})
print(set1)
print(set2)

# sets cannot have their items accessed by index (since it is unordered...use a for loop instead)

# .add(), .remove(), .discard(), .clear(), .copy(), .union(), .intersection(), .difference()
set1 = {1, 2, 3}
set2 = {4, 5, 6}
set3 = set1 | set2  #same as set3 = set1.union(set2)
print(set3)

set4 = set1 & set3 #same as set4 = set1.intersection(set3)
print(set4)

set5 = set4 - set3 #same as set5 = set4.difference(set3)
print(set5)

# set comprehension
comp1 = {even+2 for even in range(2, 11, 2)}
print(comp1)

comp2 = {char.lower() for char in "ALLCAPS"}
print(comp2)