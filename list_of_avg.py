def average(numbers):
    total=0
    for i in numbers:
        total=total+i
        count=len(numbers)
        avg=total/count
    return avg

print(average([1,2,3,4]))  

