class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        pos=[]
        neg=[]
        for i in nums:
            if i>0:
                pos.append(i)
            else:
                neg.append(i)
        merged = [x for pair in zip(pos, neg) for x in pair] 
        merged.extend(pos[len(pos):])  
        merged.extend(neg[len(neg):])  
        return merged
