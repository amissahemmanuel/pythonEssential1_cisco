#Vowel Eater
word_without_vowels = ""

user_word = input("Enter any word: ")
user_word = user_word.upper()

vowels = ['A','E','I','O','U']


for letter in user_word:

    if letter in vowels:
        continue
    word_without_vowels = word_without_vowels + letter

print(word_without_vowels)
