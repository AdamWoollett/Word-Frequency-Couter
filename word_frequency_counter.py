#Use a dictionary to store the frequency of each word in the text
text = "This is a sample text. It contains some words. Some words are repeated, like 'is' and 'words'."

#Defining the overall function for this process
def frequency_of_words(text):
    #Check if the input is not empty
    if not text:
        return {}
    #Remove punctuation and make lowercase to make the words as similar as possible
    edited_text = text.lower().replace(",","").replace(".","").replace("!","").replace("?","").replace("'","")
    #Split the string into words list (note, split can just be written as split() and still work fine).
    words = edited_text.split(" ")
    #Create the blank dictionary
    frequency_dictionary = {}
    #Defining a function to iterate over the words list to fill out frequency dictionary.
    def find_frequencies(words, index):
        #Add a check for if all the words have now been processed
        if index == len(words):
            return
        #If not all processed, take current word
        word = words[index]
        #Update the dictionary based on if the word is already in it
        if word in frequency_dictionary:
            frequency_dictionary[word] += 1
        else:
            frequency_dictionary[word] = 1
        #Recursive call to start the function over with the next indexed word
        find_frequencies(words, index + 1)

    #Here is where the function is now called, starting with an index of 0
    find_frequencies(words,0)
    #The final line of frequency_of_words to give an output
    return frequency_dictionary

#Call the main function now. As the dictionary is scoped within the function, need to create a new variable to remember the output
word_frequency_output = frequency_of_words(text)
#Print the output
#print(word_frequency_output)
for word, count in word_frequency_output.items():
    print(f"{word}: {count}")

#Print the original string
print(f"The original string:", text)
    