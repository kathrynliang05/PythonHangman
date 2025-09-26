# *****************************************************
#
#   This is my attempt at making hangman in Python!
#
#   The word txt file I got from this link:
#       https://www.ef.edu/english-resources/english-vocabulary/top-3000-words/
#   Hopefully they are all appropriate--I didn't read through all of them.
#
# *****************************************************

#   Hangman ASCII art test:
#             |
#             |
#           ('_')
#           / | \
#          |  |  |
#          (  |  )
#            / \\
#         __/   \\__

from solutionWord import SolutionWord


if __name__ == "__main__":


    #Instructions
    print("\n_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_")
    print("Welcome to Hangman!\n\nHere are the rules:")
    print("There is a random word you want to guess, and each turn you will guess one letter.")
    print("Everytime you guess a letter wrong, one more body part is added to your hangman.")
    print("There are 6 body parts: head, torso, two arms, and two legs.")
    print("If you are so confident in the word, you may choose to guess the whole word.")
    print("Be careful!  If you guess the entire word wrong, your game will automatically end.")
    print("If you make 6 wrong guesses, it will be game over for your hangman.  :(")
    print("If you guess the word correctly, whether with one word at a time or all at once,\nyour hangman will walk free. :)")
    print("_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_*_")

    word = SolutionWord()
    gameCycle = "continuing"
    turn = 1
    wrongGuesses = 0

    while gameCycle == "continuing":

        print("\n\n----------------------------------------")
        print(f"**** TURN #{turn} ****\n")
        turn += 1

        if wrongGuesses == 0:
            print("             |")
            print("             |")
            print()
            print()
            print()
            print()
            print()
            print()
        elif wrongGuesses == 1:
            print("             |")
            print("             |")
            print("           ('_')")
            print()
            print()
            print()
            print()
            print()
        elif wrongGuesses == 2:
            print("             |")
            print("             |")
            print("           ('_')")
            print("             | ")
            print("             |  ")
            print("             |  ")
            print()
            print()
        elif wrongGuesses == 3:
            print("             |")
            print("             |")
            print("           ('_')")
            print("             | ")
            print("             |  ")
            print("             |  ")
            print("            /")
            print("         __/ ")
        elif wrongGuesses == 4:
            print("             |")
            print("             |")
            print("           ('_')")
            print("             | ")
            print("             |  ")
            print("             |  ")
            print("            / \\")
            print("         __/   \\__")
        elif wrongGuesses == 5:
            print("             |")
            print("             |")
            print("           ('_')")
            print("             | \\")
            print("             |  |")
            print("             |  )")
            print("            / \\")
            print("         __/   \\__")

        print()
        print("THE WORD:")
        print("\t", end=" ")
        word.printKnownLetters()

        if '_' not in word.getKnownLetters():
            gameCycle = "WIN"
            break

        print("\n\nHere are your guessed letters:\n\t", end=" ")
        word.printGuessedLetters()

        guessWholeWord = int(input("\n\nDo you want to (1) guess a letter, or (2) guess the whole word? "))
        if guessWholeWord == 1:

            # Guessing a letter
            guessLetter = input("\nGuess a letter: ").lower()
            guessSuccess = word.guessLetter(guessLetter)

            while guessSuccess == 2:
                print("You already guessed the letter " + guessLetter + ".")
                guessLetter = input("Guess a letter: ").lower()
                guessSuccess = word.guessLetter(guessLetter)

            if guessSuccess == 1:
                print(f"Yay! The letter {guessLetter} is in the word.")
            else:
                print("Dang! Your guess isn't in the word.")
                wrongGuesses += 1
                if wrongGuesses == 6:
                    gameCycle = "lost"
        else:
            # Guessing whole word
            wholeGuess = list(input("Enter a word: "))
            if wholeGuess == word.getFullWord():
                gameCycle = "WIN"
            else:
                gameCycle = "lost"




    if gameCycle == "lost":
        print("Oh no!  You lost!")
        print("             |")
        print("             |")
        print("           ('o')")
        print("           / | \\")
        print("          |  |  |")
        print("          (  |  )")
        print("            / \\")
        print("         __/   \\__")

        print(f"\nThe word was:", end=" ")
        word.printFullWord()
    else:
        # Firework ASCII art is from Joan Stark on ASCII Art Archive
        # Titled "Fireworks over city - Cleveland" (Shoutout to Cleveland!!)
        # Link: https://www.asciiart.eu/holiday-and-events/fireworks

        print("\n                                 .''.")
        print("       .''.             *''*    :_\\/_:     . ")
        print("      :_\\/_:   .    .:.*_\\/_*   : /\\ :  .'.:.'.")
        print("  .''.: /\\ : _\\(/_  ':'* /\\ *  : '..'.  -=:o:=-")
        print(" :_\\/_:'.:::. /)\\*''*  .|.* '.\\'/.'_\\(/_'.':'.'")
        print(" : /\\ : :::::  '*_\\/_* | |  -= o =- /)\\    '  *")
        print("  '..'  ':::'   * /\\ * |'|  .'/.\\'.  '._____")
        print("      *        __*..* |  |     :      |.   |' .---\"|")
        print("       _*   .-'   '-. |  |     .--'|  ||   | _|    |")
        print("    .-'|  _.|  |    ||   '-__  |   |  |    ||      |")
        print("    |' | |.    |    ||       | |   |  |    ||      |")
        print(" ___|  '-'     '    \"\"       '-'   '-.'    '`      |____")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

        print("YAY! YOU GUESSED THE WORD!!")





