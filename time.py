
import time
import random

n = 1000000
arr = sorted(random.sample(range(n * 2), n))
target = arr[-1]

# Linear Search
start = time.perf_counter()

for i in range(len(arr)):
    if arr[i] == target:
        break

linear_time = time.perf_counter() - start

# Binary Search
start = time.perf_counter()

left = 0
right = len(arr) - 1

while left <= right:
    mid = (left + right) // 2

    if arr[mid] == target:
        break
    elif arr[mid] < target:
        left = mid + 1
    else:
        right = mid - 1

binary_time = time.perf_counter() - start

print("Linear Search:", linear_time)
print("Binary Search:", binary_time)
