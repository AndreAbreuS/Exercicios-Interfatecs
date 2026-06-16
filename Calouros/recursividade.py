def fatorial(n):
    if n <= 1:
        return 1
    return n * fatorial(n-1)

a = int(input())
print(fatorial(a))
