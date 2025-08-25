# program to accept the string and returning the string removing vowel letters from it

def removing_vowels(string):
    remaining = ""
    for i in string:
        if i.isalpha():
            if i in 'aeiou':
                continue
            else:
                remaining= remaining+i
    return remaining


user_input=input("Enter a string: ").lower()

result = removing_vowels(user_input)

print(f"The string after removing vowel letters is: {result}")
