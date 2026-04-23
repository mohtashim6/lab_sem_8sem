import numpy as np

arr = np.arange(1, 101)

print("Prime numbers between 1 and 100:")

for num in arr:
    if num > 1:
        is_prime = True
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            print(num, end=" ")
