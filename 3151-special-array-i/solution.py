class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        for i in list(zip(nums, nums[1:])):
            if (i[0]%2==0 and i[1]%2!=0) or (i[0]%2!=0 and i[1]%2==0 ):
                continue
            else:
                return False
        return True