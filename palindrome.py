def string(text):
    if text==text[::-1]:
        return "it is a palindrome."
    else:
        return "it is not palindrome."
    
print(string("hello"))