# String Manipulation Examples
sentence = input("Enter a sentence: ")

#uppercase
uppercase_sentence = sentence.upper()
print("Uppercase:", uppercase_sentence)

#reverse order snetence
reverse_sentence=sentence[::-1]
print("Reverse Order:", reverse_sentence)

# Count number of vowels in the sentence

vowels = "aeiouAEIOU"
count = 0

for char in sentence:
    if char in vowels:
        count = count + 1

print("Number of vowels:", count)

#Replace space with (-)
modified_sentence = sentence.replace(" ", "-")
print("Modified Sentence:", modified_sentence)

