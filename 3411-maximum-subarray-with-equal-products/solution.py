class Solution:
    def maxLength(self, nums: List[int]) -> int:
        lst=[]
        subarrays = []
        for start in range(len(nums)):  
            for end in range(start + 1, len(nums) + 1): 
                subarrays.append(nums[start:end])
        for i in subarrays:
            if math.prod(i)==reduce(math.lcm, i)*reduce(math.gcd, i):
                lst.append(len(i))
        return max(lst)