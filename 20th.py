def fact(n):
    if n<=1:
        return 1
    else:
        return n*fact(n-1)
def sum(n):
    return 1-1/fact(n+1)
print(sum(1))
