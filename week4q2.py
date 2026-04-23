x = input("enter the string:")
l = len(x)
f = True
for i in range(l//2):
  if x[i] != x[-(i+1)]:
    print(x,"is not a palindrome")
    f = False
    break

if f == True:
  print(x,"is a palindrome")