def sumOfDigit(number):
    sum=0
    for digits in str(number):
            sum=int(digits)+sum
    return sum

print(sumOfDigit(123))