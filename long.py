def permute(arr):
    if len(arr) == 0:
        return [[]]
    permutations = []
    for i in range(len(arr)):
        current = arr[i]
        remaining = arr[:i] + arr[i+1:]
       # print(remaining)
        for p in permute (remaining):
            permutations.append([current] + p)
          
    return permutations

a=[1,2,3]
s=permute(a)
print(s)

