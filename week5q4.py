import numpy as np

arr = np.array([5, 10, 15, 20, 25, 30, 35, 40, 45, 50])

print("First element:", arr[0])
print("Last element:", arr[-1])
print("Element at index 3:", arr[3])

print("Elements from index 2 to 6:", arr[2:7])
print("First five elements:", arr[:5])
print("Elements from index 5 to end:", arr[5:])
print("Every second element:", arr[::2])
