def vowel_string(text):
    str=text.upper()
    vowels='AEIOU'
    count=0
    for i in str:
        if i in vowels:
            count = count + 1
    
    return count

print(vowel_string('hello'))    
