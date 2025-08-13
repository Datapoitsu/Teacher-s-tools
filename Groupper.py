## -------------------- Groupper -------------------- ##
#Written By: Aarni Junkkala

# Guide:
#   This is a tool to separate a class of students into smaller groups.
#   Replace the names names.txt file with your students names.
#   The tool will try to make the groups of the given size.
#   The tool will prefer to make multiple smaller groups,
#   rather than leaving a group with a single member.
#   Put # symbol in front of the name that needs to be skipped.

import random
import math

def shuffle(arr):
    for i in range(len(arr)):
        r = random.randint(0,len(arr) - 1)
        holder = arr[r]
        arr[r] = arr[i]
        arr[i] = holder
    return arr

def SmallestArrIndex(arr):
    if type(arr) != list or len(arr) <= 0:
        return -1
    smallest = 0
    count = len(arr[0])
    if count == 0:
        return smallest
    for i in range(1,len(arr)):
        if len(arr[i]) < count:
            smallest = i
            count = len(arr[i])
            if count == 0:
                return smallest
    return smallest

def printResult(groups,names):
    for i in range(len(groups)):
        print(str(i+1) + ".",end=" ")
        for k in range(len(groups[i])):
            print(groups[i][k], end=" ")
        print()
    print("Total names:", len(names))
    print("Total groups:",len(groups))

def ReadNames():
    fileName = input("File of the namelist: ")
    if fileName == "":
        fileName = "names.txt"
    names = []
    with open(fileName) as f:
        for x in f:
            if x[0] != "#":
                names.append(x[:-1])
    return names

def GenerateEmptyArrays(count):
    arr = []
    for i in range(count):
        arr.append([])
    return arr

def SetGroups(names, groups):
    while(len(names) > 0):
        r = random.randint(0,len(names) - 1)
        groups[SmallestArrIndex(groups)].append(names[r])
        names.pop(r)

names = shuffle(ReadNames())
groupSize = 4
try:
    groupSize = int(input("Input max size of a group: "))
except:
    pass
groups = GenerateEmptyArrays(math.ceil(len(names) / groupSize))
SetGroups(names[:],groups)
printResult(groups,names)