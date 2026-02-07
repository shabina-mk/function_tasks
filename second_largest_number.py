def secondLargestNumber(numbers):
    numbers.sort(reverse=True)
    return numbers[1]

print(secondLargestNumber([1,2,3,4,5]))
