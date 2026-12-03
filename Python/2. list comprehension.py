# a) Print positive numbers from a list
num = []
n = int(input("Number of elements in the list: "))
print("Enter the elements:")
for i in range(n):
    x = int(input(""))
    num.append(x)

print("List:", num)
print("Positive numbers:")
for x in num:
    if x > 0:
        print(x)

# b) Print squares of the first n numbers
sq = [i ** 2 for i in range(1, n + 1)]
print("\nSquares of the first", n, "numbers:", sq)

# c) Find the vowels in a word without duplicates
word = input("\nEnter a word: ")
vowels = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
wordvowels = []
for x in word:
    if x in vowels and x not in wordvowels:
        wordvowels.append(x)
print("Vowels in", word, "are:", wordvowels)

# d) Print the Unicode value of each character
word = input("\nEnter a word: ")
print("Ordinal values of", word, "are:")
for x in word:
    print(x, ":", ord(x))
