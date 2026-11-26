# challenge3 플레이어가 이겼는지 확인
import random
word_list = ["aardvark","baboon","camel"]
chosen_word = random.choice(word_list)
# print(chosen_word) # 추측을 위해 단어를 모르게 하기 위해서 설정함

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print(placeholder)

# TODO-1: - Use a while loop to let the user guess again.

guess = input("Guess a letter: ").lower()

display = ""

# TODO-2: Change the for loop so that you keep the previous correct letters in display.

for letter in chosen_word:
    if letter == guess:
        display += letter
    else:
        display += "_"
print(display)

# 잠시 보류 추후 되돌아가서 직접해볼 예정