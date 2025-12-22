newList = [3, 4.55, True, "hey", [4, 5, 6]]
newList1 = list("Today is Monday")
print("e" in newList1)
print("a" not in newList1)

listOfLists = [[0,2], [4,6], [8,10], [12,14]]
print(listOfLists[0])
print(listOfLists[3][1])
stringList = ["chair", "table", "desk", "lamp", "bed"]
print(stringList[-5])
print("Most people own at least " + str(listOfLists[0][1]) + " " + stringList[0] + "s.")
thirdList = [0.98, 8.76, 6.54, 4.32]
print(thirdList[1:])
print(thirdList[1:2])
print(thirdList[:1])

arctic_animals = ["penguin", "elephant", "polar bear", "walrus", "tiger", "reindeer"]
del arctic_animals[-2]
arctic_animals.remove("elephant")
arctic_animals.append("arctic fox")
arctic_animals.insert(2, "snowy owl")
arctic_animals.sort()
print(arctic_animals)
print(arctic_animals.index("reindeer"))
print(arctic_animals.pop())

#lists are mutable, strings are immutable

ex_1 = "No, you can't"
ex_2 = "Yes" + ex_1[3:11] + "!"
print(ex_2)

#mutable types are stored by reference, immutable types are stored by value

import copy
ex3 = [1, 2, 3, 4, 5]
ex4 = copy.deepcopy(ex3)    #copy of the whole list
ex4[2] = 6
print(ex3)
print(ex4)

ex5 = 2 + \
      3 + \
      5
print(ex5)

ex6 = "hello" + \
      "world"
print(ex6)

ex7 = "The Emp\
ire Strikes \
Back"
print(ex7)
