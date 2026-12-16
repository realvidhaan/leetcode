class Solution:
    def differenceOfSum(self, nums: List[int]) -> int:
        lst=[]
        for i in nums:
            for j in str(i):
                lst.append(int(j))
        return sum(nums)-sum(lst)