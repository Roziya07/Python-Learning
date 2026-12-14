def merge_sort(a):
    if len(a) <= 1:
        return a

    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    return result + left[i:] + right[j:]

a=[5, 2, 9, 1]
print(merge_sort(a))

assert merge_sort([5, 2, 9, 1]) == [1, 2, 5, 9]
assert merge_sort([]) == []
assert merge_sort([42]) == [42]
assert merge_sort([10, 8, 6, 4, 2]) == [2, 4, 6, 8, 10]
assert merge_sort([3, -1, 4, 3, -5, 0]) == [-5, -1, 0, 3, 3, 4]

print("Barcha testlar muvaffaqiyatli o'tdi!")