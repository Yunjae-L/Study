# Challenge1 : 무작위 단어 고르고, 정답확인

import random
word_list = ["aardvark","baboon","camel"]

# TODO-1 - Randomly choose a word from the word_list and assign it to a variable called chosen_word. Then print it.
chosen_word = random.choice(word_list)
# print(chosen_word) # 추측을 위해 단어를 모르게 하기 위해서 설정함

# TODO-2 - Ask the user to guess a letter and assign their answer to a variable called guess. Make guess lowercase.
guess = input("Guess a letters: ").lower()
print(guess)

# # TODO-3 - Check if the letter the user guessed (guess) is one of the letters in the chosen_word. Print "Right" if it for letter in random_choose:
for letter in chosen_word:
    if letter == guess:
        print("Right")
    else:
        print("Wrong")
