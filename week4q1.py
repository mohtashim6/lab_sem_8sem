a = []
print("enter the size of list:")
n = int(input())
print("enter the elements:")
sum = 0
for i in range(n):
  x = int(input())
  a.append(x)
  sum = sum + x

avg = sum//n

print("sum is:",sum)
print("average is:",avg)

