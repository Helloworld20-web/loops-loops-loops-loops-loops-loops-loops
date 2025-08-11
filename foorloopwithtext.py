sentence = input(("Please input a sentence: "))
sentenced = sentence.split()
BigWordYes = 0

for wrd in sentenced:
    wrdd = len(wrd)
    if(wrdd > BigWordYes):
        BigWordYes = wrdd

print("\nLargest Word: ")

for wrd in sentenced:
    wrdd = len(wrd)
    if(wrdd == BigWordYes):
        print(wrdd)