import random
import time

# implementation of binary search algorithm
# proving that binary search is faster than naive or iteration based search
# logic of simple search -- search entire list and ask if a value is equal to target
# logic of binary search -- scan the list by diving the list in half. We define a low pointer and high value. The algorithm returns the index of our target value in the list

def simpleSearch(l, target):
    # l = [1, 2, 3, 4, 5]
    for i in range(len(l)):
        if l[i] == target:
            return i
    return -1

# binary search uses divide and conquer to find the target value index number
# here we leverage the fact that the list is sorted in ascending order to search fast

def binarySearch(l, target, low = None, high = None):
    if low is None:
        low = 0

    if high is None:
        high = len(l) - 1

    if high < low:
        return -1
    # example l = [1, 2, 3, 4, 5, 6]
    # we define a midpoint
    midpoint = (low + high) // 2

    if l[midpoint] == target:
        return midpoint
    elif l[midpoint] > target:
        return binarySearch(l, target, low, midpoint - 1)
    else:
        # target > l[midpoint]
        return binarySearch(l, target, midpoint + 1, high)
    
if __name__ ==' __main__':
    l = [1, 3, 5, 10, 12]
    target = 4
    print(simpleSearchSearch(l, target))
    print(binarySearch(l, target))

length = 10000
# building a sorted list of 10000 entries

sortedList = set()
while len(sortedList) < length:
    sortedList.add (random.randint(-3*10000, 3*10000))
sortedList = sorted(list(sortedList))

start = time.time()
for target in sortedList:
    simpleSearch(sortedList, target)
end = time.time()
print("Simple search time: ", (end - start)/length, "Seconds")

for target in sortedList:
    binarySearch(sortedList, target)
end = time.time()
print("Binary search time: ", (end - start)/length, "Seconds")