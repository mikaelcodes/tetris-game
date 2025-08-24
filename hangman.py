file = open('words.txt')
words = file.readlines()
words = [word.strip() for word in words]
import random
orginal_word = random.choice(words)
guess_space = ["_"] * len(orginal_word)
print(orginal_word)
print(guess_space)
for i in range(10):
    user_enter_chacter = input('please enter you character: ')
    index = 0
    for character in orginal_word:
        if character == user_enter_chacter:
            guess_space[index] = user_enter_chacter
        index = index + 1
    print(guess_space)

print(orginal_word)