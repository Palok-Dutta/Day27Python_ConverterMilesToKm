def add(*n):
    a=0
    for item in n:
        a+=item
    print(a)
add(1,2,3,4,5,6,7,8,9,1,2)

def calculate(**kwargs):
    print(kwargs)

calculate(add=4, divide=3)