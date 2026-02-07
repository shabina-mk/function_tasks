def power(base,exponent):
    result=1
    for i in range(exponent):
        result=result*base
    return result

print(power(3,3))