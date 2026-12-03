list1 = []
list2 = []
m = int(input("Enter the limit of List 1: "))
print("Enter elements of List 1:")
for i in range(0, m):
    value = int(input())
    list1.append(value)
n = int(input("Enter the limit of List 2: "))
print("Enter elements of List 2:")
for i in range(0, n):
    value = int(input())
    list2.append(value)
print("List 1:", list1)
print("List 2:", list2)
if len(list1) == len(list2):
    print("Both list1 and list2 are of same length")
else:
    print("Both list1 and list2 are not of same length")
if sum(list1) == sum(list2):
    print("The sum of list1 and list2 are same")
else:
    print("The sum of list1 and list2 are not same")
list3 = [each for each in list1 if each in list2]
print("Same members are:", list3)
