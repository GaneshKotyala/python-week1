nums = [5,4,-1,7,8]

current = 0
best = nums[0]

for i in nums :
    fresh = i
    if current + fresh > fresh :
        current = current  + fresh
    else :
        current = fresh
    if current > best :
        best = current
print(best)

