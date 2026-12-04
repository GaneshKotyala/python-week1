'''
problem 88:

nums1 = [0]
m = 0
nums2 = [1]
n = 1

approach 1
nums1[:] = (sorted(nums1[:m] +nums2))
print(nums1)

approach 2
i = m - 1
j = n - 1
k = m + n -1

while i >= 0 and j >= 0:
    if nums1[i] >= nums2[j] and m:
        nums1[k] = nums1[i]
        i -= 1
    elif nums1[i] < nums2[j]:
        nums1[k] = nums2[j]
        j -= 1
    k -= 1

print(nums1)

while j >= 0 :
    nums1[k] = nums2[j]
    j -= 1
    k -= 1

print(nums1)


problem 350
class Solution(object):
    def intersect(self, nums1, nums2):
        seen = {}
        arr = []
        for i in nums1:
            if i in seen :
                seen[i] += 1
            else :
                seen[i] = 1
        for i in nums2:
            if i in seen and seen[i] != 0:
                arr.append(i)
                seen[i] -= 1
        return arr

problem 202
n = int(input("enter : "))
v1:
def sum_squares(n) :
    x = 0
    while n > 0 :
        x += pow(n % 10, 2)
        n = n // 10
    return x

p = sum_squares(n)
seen = set([])
while True :
    if p in seen:
        return False
        break
    elif p == 1:
        return True
        break
    else :
        seen.add(p)
        p = sum_squares(p)

v2:
class Solution(object):
    def isHappy(self, n):
        def sum_squares(n) :
            x = 0
            while n > 0 :
                x += pow(n % 10, 2)
                n = n // 10
            return x

        n = sum_squares(n)
        seen = set()
        while True :
            if n in seen:
                return False
            elif n == 1:
                return True
            else :
                seen.add(n)
                n = sum_squares(n)

'''

