sentence = input("Please input a sentence: ")
randomvar = 1

for i in range(len(sentence)):
    if(sentence[i] == ' '):
        randomvar = randomvar + 1

print("The amount of words in this sentence is:",randomvar)