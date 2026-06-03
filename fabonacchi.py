def fabonacchi(n):
    if n<=1:
        return n
    else:
        return fabonacchi(n-1) + fabonacchi(n-2)

k = int(input("enter the number: "))
for n in range(k-1):
    print(fabonacchi(n),end=",")

print(fabonacchi(k-1))