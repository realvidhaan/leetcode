class Solution:
    def findMaxK(self, nums: List[int]) -> int:
        lst=[]
        for i in nums:
            if i>0:
                if -i in nums:
                    lst.append(i)
        if len(lst)==0: return -1
        return max(lst)