n = int(input("Enter the number of elements: "))
num = []  
print("Enter the list of integers:")

for i in range(n):
    e = int(input())
    if e > 100:
        num.append("Over")
    else:
        num.append(e)
print("Entered list:", num)
