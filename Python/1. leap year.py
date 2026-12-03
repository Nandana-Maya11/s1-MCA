year1 = 2026
year2 = int(input("Enter the year: "))
print("Leap years between", year1, "and", year2, "are:")
for year in range(year1, year2 + 1):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(year)
