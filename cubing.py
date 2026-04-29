def cube(number):
    return number*number*number

def notcube(number):
    if number%3 == 0:
       return cube(number)
    else:
        print("false")

print(notcube(4))
print(cube(9))
