def countUpperAndLower(text):
    uppercount=0
    lowercount=0
    for i in text:
        if i.isupper():
            uppercount=uppercount+1
        elif i.islower():
            lowercount=lowercount+1
    return "counts of uppercase",uppercount,"counts of lowercase",lowercount
print(countUpperAndLower('Hello'))

        
