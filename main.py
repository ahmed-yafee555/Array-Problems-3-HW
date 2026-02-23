def no_name(arr):
    arrlen = len(arr)
    for i in range(arrlen):
        if arr[i] == 1:
            arr.remove(arr[i])
            arr.append(1)
    for i in range(arrlen):
        if arr[i] == 2:
            arr.remove(arr[i])
            arr.append(2)
    return arr
array = list(map(int, input().split()))
print(no_name(array))