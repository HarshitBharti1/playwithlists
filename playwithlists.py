L = [852352982342849834, 85323983752923586762352, 8909058239082358239923, 85823898536786252854, 234253268976867423924, 8698529258252552452509]
print("Original list", L)

#variable to store the list
count = 0

for i in L:
    count += i

#divide the total elements
avg = count/len(L)

print("sum = ", count)
print("average = ", avg)

L.sort()

#printing first element
print("Smallest element is: ",L[0])

#printing last element
print("Largest element: ", L[-1])