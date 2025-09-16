sentence = "The!quick!brown!fox!jumps!over!the!lazy!dog."

cleaned_sentence = sentence.replace("!", " ")
print(cleaned_sentence)

uppercase_sentence = cleaned_sentence.upper()
print(uppercase_sentence)

reversed_sentence = cleaned_sentence[::-1]
print(reversed_sentence)
