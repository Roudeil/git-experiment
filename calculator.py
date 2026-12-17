def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multply(a,b):
    return a*b

def square(a):
    return a*a

def divide(a,b):
    if b == 0:
        return "Error: division by zero"
    return a/b

def power(a,b):
    return a**b

def double(a):
    if not a:
        return None
    return a*2

def mod(a,b):
    return a%b

def average(values):
    if not values:
        return None
    return sum(values)/len(values)

def cube(a):
    return a*a*a

def maximum(values):
    if not values:
        return None
    return max(values)

def is_even(a):
    if not a:
        return None
    return a % 2 == 0

def absolute(a):
    if a < 0:
        return -a
    return a

def first(values):
    if not values:
        return None
    return values[0]

def is_positive(a):
    if not a:
        return None
    return a > 0

if __name__ == "__main__":
    print("2 + 3 =",add(2,3))
    print("5 - 2 =",subtract(5,2))
    print("1 / 0 =",divide(1,0))
    print("2 ** 3 =",power(2,3))


    print("10 % 3 =",mod(10,3))
    print("3 cubed =",cube(3))

    print("absolute(-5) =", absolute(-5))
