def fibonacci(number):
    first=0
    scnd=1
    fib_list=[]
    if number<=0:
        return "Enter a positive number:"
    
    for i in range(number):
        fib_list.append(first)
        fib=first+scnd
        first=scnd
        scnd=fib
    return fib_list


print(fibonacci(5))