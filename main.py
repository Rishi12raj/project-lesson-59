def max_difference(arr):
    if not arr or len(arr) < 2:
        return 0

    min_val = arr[0]
    max_val = arr[0]

    for num in arr[1:]:
        if num < min_val:
            min_val = num
        elif num > max_val:
            max_val = num
            
    return max_val - min_val

a = [4, 5, 234, 2, 6, 82, 234, 5234]
result = max_difference(a)
print("input array :",a)
print("max difference :",result)
