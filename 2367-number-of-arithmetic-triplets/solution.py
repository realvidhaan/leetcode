class Solution:
    def arithmeticTriplets(self, nums: List[int], diff: int) -> int:
        count=0
        for i in list(combinations(nums, 3)):
            if i[1]-i[0]==diff and i[2]-i[1]==diff:
                count+=1
        return count