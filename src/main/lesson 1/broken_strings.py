def check_word(word: str) -> None:
    "Check word case."
    if word.upper() == word:
        print("Upper match!")
    elif word.lower() == word:
        print("Lower match!") #Lower match!
    elif word.capitalize() == word:
        print("Capitalize match!")
    else:
        print("No match.") #No match.

input = "bye"
check_word(input)
