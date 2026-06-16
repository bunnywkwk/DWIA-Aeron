value = str(input("Enter a string: ")).lower()

value_change = str(input("Enter a word to replace: ")).lower()
new_word = str(input("Enter a new word: "))

change = value.replace(value_change, new_word)
new_word.lower()

print(change.capitalize())

