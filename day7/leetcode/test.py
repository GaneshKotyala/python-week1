"""#problem 66
def main():
     print(plusOne([9, 9, 9], 3 - 1))

def plusOne(nums, l) :
    if l >= 0 :
        if nums[l] != 9 :
            nums[l] += 1
            return nums 
        else:
            nums[l] = 0
            l -= 1
            print(l)
            return plusOne(nums, l) 
    else :
        nums.insert(0,1)
        return nums

def main():
     print(romanToInt("MCMXCIV"))

# problem 13
def romanToInt( s):
    k = {"I" : 1, "V" : 5, "X" : 10, "L" : 50, "C" : 100, "D" : 500, "M" : 1000}
    num = k[s[len(s)-1]]
    for i in range(len(s)-2, -1, -1) :
        if k[s[i]] < k[s[i+1]]  :
            num -= k[s[i]]
        elif k[s[i]] >= k[s[i+1]] :
            num += k[s[i]]
    return num


main()
"""

# problem 122
prices = [1,2,3,4,5]
profit = 0
for i in range(1, len(prices)) :
    if prices[i] > prices[i-1] :
        profit += (prices[i] - prices[i-1]) 
        print

print(profit)