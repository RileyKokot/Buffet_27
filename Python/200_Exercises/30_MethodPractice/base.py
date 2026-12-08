#-------------Methods-------------
# This method should return the largest of 3 integers
def largestOfThree(x, y, z):
    bigg = ""
    if(x > y) and (x> z):
        bigg = (x)
    if(x < y) and (y > z):
        bigg = (y)
    if(z > y) and (x < z):
        bigg = (z)

# This method should combine all the words in the list into a sentence with spaces between
def formSentence(wordList):
    wordss = ""
    for i in range(0, len(wordList)):
        wordss = wordss  + wordList[i] + " "
    return(wordss)



# This method should combine all the words in the list in reverse into a sentence with spaces between
def reverseSentence(wordList):
    wordss = ""
    for i in range(len(wordList)-1, 0):
        wordss = wordss  + wordsList[i] + " "
    return(wordss)

    

#--------------Code--------------
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
c = int(input("Enter another number: "))

ans = largestOfThree(a, b, c)
print("The largest of the three numbers is " + str(ans))
print()

words = ["This", "will", "become", "the", "coolest", "sentence", "yahoo"]
sentence = formSentence(words)
print(sentence)

print()
print("The same sentence backwards!")
sentence = reverseSentence(words)
print(sentence)