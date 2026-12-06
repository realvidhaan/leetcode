class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        lst=[]
        for i in range(1, len(nums)+1):
            lst.append(sum(nums[:i]))
        return lst