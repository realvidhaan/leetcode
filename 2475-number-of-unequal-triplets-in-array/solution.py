class Solution:
    def unequalTriplets(self, nums: List[int]) -> int:
        count=0
        for i in list(combinations(nums, 3)):
            if len(set(i))==len(i):
                count+=1
        return count