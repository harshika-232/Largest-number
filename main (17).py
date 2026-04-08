from functools import cmp_to_key
def largestNumber(nums):
    nums = list(map(str, nums))
    def compare(x, y):
        if x + y > y + x:
            return -1
        else:
            return 1
    nums.sort(key=cmp_to_key(compare))
    result = ''.join(nums)
    return "0" if result[0] == "0" else result
print(largestNumber([10,2]))        
print(largestNumber([3,30,34,5,9])) 