def count_vowels(text):
    vowels: str = "aeiouAEIOU"
    count: int = 0

    for character in text:
        if character in vowels:
            count += 1

    return count


input_text: str = input("Enter a string: ").strip()
print(f"The number of vowels in the input string is: {count_vowels(input_text)}")