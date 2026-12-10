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
        return None
    return a/b

def power(a,b):
    return a**b

def absolute(a):
    if a < 0:
        return -a
    return a

if __name__ == "__main__":
    print("2 + 3 =",add(2,3))
    print("5 - 2 =",subtract(5,2))
    print("1 / 0 =",divide(1,0))
    print("2 ** 3 =",power(2,3))
    print("absolute(-5) =", absolute(-5))