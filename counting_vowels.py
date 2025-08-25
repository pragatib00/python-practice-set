def checking_string(string):
    vowels = 0
    consonants = 0
    
    for i in string:
        if i.isalpha():  # only count letters
            if i in "aeiou":
                vowels += 1
            else:
                consonants += 1
    
    return vowels, consonants


user_input = input("Enter a string: ").lower()
vowels, consonants = checking_string(user_input)
print(f"The number of vowels is {vowels} and consonants is {consonants}")
