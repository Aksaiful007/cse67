x, y = map(int, input().split())
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a    
def lcm(a, b):
    return a * b // gcd(a, b)   
print(f"THE GCD of {x} and {y} is: {gcd(x, y)}")
print(f"THE LCM of {x} and {y} is: {lcm(x, y)}")