"""
 problem 11
height = [1,8,6,2,5,4,8,3,7]

left = 0
right = len(height) - 1
max = 0

while left < right :
    area  = min(height[right],height[left])*(right-left)
    if area > max :
        max = area
    if height[right] < height[left] :
        right -= 1
    else :
        left += 1
    print(area,max)

print("max: ",max)

problem 20
obj = {"]":"[","}":"{",")":"(" }
stack = []
def isValid(s) :
    s = list(s)
    for i in s :
        print(i)
        if i in obj.values() :
            stack.append(i)
            print(stack)
        elif stack and obj[i] == stack[-1] :
            stack.pop()
        else :
            return False
    if len(stack) == 0:
        return True
    else :
        return False
    
isValid("()[{]}]")

problem 9
def isPalindrome(self, x):
        :type x: int
        :rtype: bool
approach 1        
        num = x
        r_num = 0
        while x > 0 :
            i = x%10
            x = x//10
            r_num = r_num*10 + i
        if num == r_num :
            return True
        else :
            return False
approach 2
        x = str(x)
        return x == x[::-1] 

problem 14
strs1 = ["flower","flow","flight"]
def prefix(strs):
    first = strs[0]
    for i in range(len(first)) :
        for word in strs[1:] :
            if word[i] != first[i] or len(word) < i :
                return first[:i]
    return first


print(prefix(strs1))
"""
def search(nums, target):
            """
            :type nums: List[int]
            :type target: int
            :rtype: int
            """
            n = len(nums)
            c = n 
            while c != 0:
                if nums[n//2] == target :
                    return n//2
                elif nums[n//2] > target :
                    n = (len(nums) - n)//2
                    c -= 1
                else :
                    n = (len(nums) - n)//2
                    c -=   1
            return -1

print(search([1,2,3,4,5,6,7], 7))
        
        


