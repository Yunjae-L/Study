# challenge2 빈칸을 맞춘 글자 변경
import random
word_list = ["aardvark","baboon","camel"]
chosen_word = random.choice(word_list)
# print(chosen_word) # 추측을 위해 단어를 모르게 하기 위해서 설정함

# TODO-1: Create a "placeholder" with the same number of blanks as the chosen_word
placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print(placeholder)

guess = input("Guess a letter: ").lower()

# TODO-2: Create a "display" that puts the guess letter in the right positions and _ in the rest of the string.""

display = ""

for letter in chosen_word:
    if letter == guess:
        display += letter
    else:
        display += "_"
print(display)