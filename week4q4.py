a = []
d = []

print("Enter the size of list:")
n = int(input())

print("Enter the elements:")

for i in range(n):
    x = int(input())
    a.append(x)
    d.append(x)

for i in range(n):
    for j in range(0, n - i - 1):

        if a[j] > a[j + 1]:
            t = a[j]
            a[j] = a[j + 1]
            a[j + 1] = t

        if d[j] < d[j + 1]:
            t = d[j]
            d[j] = d[j + 1]
            d[j + 1] = t

print("Ascending sorted list:", a)
print("Descending sorted list:", d)
19