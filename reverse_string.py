def string(text):
    reverse_string=""
    for i in text:
        reverse_string=i+reverse_string
    return reverse_string

print(string('hello'))
