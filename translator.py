translationDict = {}

def sortIntoList(list, entry): #Basically just the insertion part of insertion sort
    list.append(()) # Need to resize the list anyway and adding this here makes hte loop work more nicely
    # Case: we are at position (index), which has been made empty for us. We will either fill it with our entry, or side in the next higher item from the left
    for index in range(len(list) - 1,0,-1):
        if list[index - 1][1] < entry[1]:
            list[index] = list[index-1]
        else:
            list[index] = entry
            return
    if list[0][1] < entry[1]:
        list[1] = list[0]
        list[0] = entry
        return
    list[1] = entry

def getSimilarWords(word, library, limit=5, smallestMeaningfulString=3):
    similarWords = [] #sorted tuples of (word, score), where [0] is most similar
    for compare in library:
        score = 0
        # Take substrings of the smaller word and try to put them in the bigger word
        if len(word) < len(compare):
            smaller = word.lower()
            larger = compare.lower()
        else:
            smaller = compare.lower()
            larger = word.lower()
        for wordLength in range(len(smaller),smallestMeaningfulString-1,-1):
            for startingIndex in range(0,len(smaller) - wordLength +1):
                substr = smaller[startingIndex:(startingIndex+wordLength)]
                if substr in larger:
                    score = len(substr)
                    break
            if score != 0:
                break
        if score > 0:
            if len(similarWords) == 0:
                similarWords.append((compare,score))
            elif len(similarWords) < limit:
                sortIntoList(similarWords, (compare,score))
            elif score > similarWords[-1][1]:
                similarWords.pop()
                sortIntoList(similarWords, (compare,score))
    return similarWords

def readDictIntoMemory(dictPath): # Return true if switched successfully
    if dictPath == "!quit":
        exit(0)
    try:
        with open(dictPath, "r") as file:
            for line in file:
                try:
                    splitLines = line.split(",")
                    translationDict[splitLines[0]] = splitLines[1].rstrip("\n")
                except:
                    pass
        return True
    except IOError:
        inp = input("Could not find an existing language with that name, would you like to create one? (y/n): ")
        while inp.lower() not in ("y", "yes", "n", "no"):
            inp = input("Please answer y(es) or n(o): ")
        if inp in ("y", "yes"):
            file = open(dictPath, "a")
            file.close
            return True
        return False

print("Type a sentence (case sensitive!) to translate it into your fictional language. You can also type one of the following commands:\n" \
       "!list - View your dictionary\n" \
       "!delete [word] - removes a word from your dictionary\n" \
       "!language [language] - changes to a specified language\n" \
       "!detranslate [sentence] - reverses the translation process on the given sentence\n" \
       "!quit - exits the program")
language = input("Start by selecting your language: ")
while not readDictIntoMemory(language + ".csv"):
    language = input("Select your language: ")
while True:
    inp = input("translate into " + language + ": ").strip()
    if inp == "":
        continue
    elif inp == "!list":
        print(language + " dictionary:")
        with open(language + ".csv", "r") as file:
            rawLines = file.readlines()
            for i in range(len(rawLines) - 1,-1,-1):
                splitLines = rawLines[i].split(",")
                print(splitLines[0] + "=" + splitLines[1].rstrip("\n"))
    elif inp == "!quit":
        exit(0)
    elif len(inp) > 8 and inp[:8] == "!delete ":
        word = inp[8:]
        if word in translationDict.keys():
            print("Removed \"" + word + "\" and its translation \"" + translationDict.pop(word) + "\" from the dictionary")
            with open(language + ".csv", "w") as file:
                for plain, translation in translationDict.items():
                    file.write(plain + "," + translation + "\n")
        else:
            print("Could not find that exact word in the dictionary")
    elif len(inp) > 10 and inp[:10] == "!language ":
        language = inp[10:].strip()
        readDictIntoMemory(language + ".csv")
    elif len(inp) > 13 and inp[:13] == "!detranslate ":
        words = inp[13:].split(" ")
        detranslatedSentence = ""
        for word in words:
            word = word.strip()
            detranslations = []
            for original, translation in translationDict.items():
                if word == translation:
                    detranslations.append(original)
            if len(detranslations) == 0:
                detranslatedSentence += "[unknown] "
            elif len(detranslations) == 1:
                detranslatedSentence += detranslations[0] + " "
            else:
                detranslatedSentence += "("
                for detranslation in detranslations:
                    detranslatedSentence += detranslation + "/"
                detranslatedSentence = detranslatedSentence[:-1] + ") "
        detranslatedSentence = detranslatedSentence[:-1]
        print("\"" + detranslatedSentence + "\"")
    else:
        words = inp.split(" ")
        translatedSentence = ""
        cancel = False
        for word in words:
            word = word.strip()
            if word not in translationDict.keys():
                translation = ""
                while translation == "":
                    message = "'" + word + "' does not yet have a translation. Provide one now (case sensitive) or type !ignore or !cancel."
                    similarWords = getSimilarWords(word, translationDict.keys())
                    if len(similarWords) > 0:
                        message += " Here's some similar existing words and their translations:"
                        for similarWord in similarWords:
                            message += "\n'" + similarWord[0] + "' (" + translationDict[similarWord[0]] + ")"
                    print(message)
                    translation = input(word + " = ").strip()
                    if translation == "!ignore":
                        translatedSentence += "[ignored word] "
                        continue
                    elif translation == "!cancel":
                        cancel = True
                        break
                    # Check if it already exists
                    existingWord = ""
                    for potentialExistingWord, existingTranslation in translationDict.items():
                        if translation == existingTranslation:
                            existingWord = potentialExistingWord
                            break
                    if existingWord != "":    
                        yesno = input("A word with this translation already exists (" + existingWord + "). Proceed? (y/n): ")
                        while yesno.lower() not in ("y", "yes", "n", "no"):
                            yesno = input("Please answer y(es) or n(o): ")
                        if yesno in ("n", "no"):
                            translation = ""
                            continue
                    translationDict[word] = translation
                    with open(language + ".csv", "a") as file:
                        file.write("\n" + word + "," + translation)
                    print("Added '" + translation + "' to dictionary, as the definition of the word '" + word + "'")
            translatedSentence += translationDict[word] + " "
        if not cancel:
            translatedSentence = translatedSentence[:-1]
            print("\"" + inp + "\" in " + language + ":\n\"" + translatedSentence + "\"")