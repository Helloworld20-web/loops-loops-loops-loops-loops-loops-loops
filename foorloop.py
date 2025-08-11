words = input("Please enter a word: ")

reversedwords = ('')

for i in words:
    reversedwords = i + reversedwords

print("The reversed form of", words, "is:",reversedwords)