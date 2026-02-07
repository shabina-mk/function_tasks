def leapYear(year):
    if year%4==0:
        return "it is leap year"
    else:
        return "it is not a leap year"
print(leapYear(2025))