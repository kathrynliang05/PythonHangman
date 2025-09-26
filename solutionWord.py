import random

#   This is the class for the SolutionWord custom data type

#   It includes the attributes:
#       - fullWord: a list of characters with the full word
#       - knownLetters: a list of characters with letters in order
#           - Begins with all _, letters are replaced when guessed
#       -

#   It includes the methods:
#       - printKnown()
#       - printFullWord()
#       -

class SolutionWord:
    def __init__(self):
        with open("words.txt", "r") as file:
            allLines = file.readlines()
            self.fullWord = list(random.choice(allLines).strip())
        self.knownLetters = ['_'] * (len(self.fullWord))
        self.guessedLetters = set()

    def printKnownLetters(self):
        for letter in self.knownLetters:
            print("\u0332".join(letter), end=" ")

    def printFullWord(self):
        for letter in self.fullWord:
            print("\u0332".join(letter), end=" ")

    def getLength(self):
        return len(self.fullWord)

    def getFullWord(self):
        return self.fullWord

    def getKnownLetters(self):
        return self.knownLetters

    def printGuessedLetters(self):
        sortedLetters = sorted(self.guessedLetters)
        for letter in sortedLetters:
            print(f"{letter}", end=" ")

    def guessLetter(self, guessedLetter):
        #If the letter was already guessed
        if guessedLetter in self.guessedLetters:
            return 2

        self.guessedLetters.add(guessedLetter)

        #If the letter is not in the word
        if guessedLetter not in self.fullWord:
            return 0

        #If the letter is in the word
        for i in range(0, len(self.fullWord)):
            if self.fullWord[i] == guessedLetter:
                self.knownLetters[i] = guessedLetter
        return 1