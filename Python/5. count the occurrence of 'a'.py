names = []
n = int(input("Enter number of names: "))
for i in range(n):
    name = input("Enter name: ")
    names.append(name)
count = 0
for name in names:
  if 'a' in name.lower():
     count += 1
print("List of names:", names)
print("Number of names containing 'a':", count)
