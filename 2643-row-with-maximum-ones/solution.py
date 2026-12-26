class Solution:
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
        lst=[]
        for i in mat:
            lst.append(i.count(1))
        for x, j in enumerate(mat):
            if j.count(1)==max(lst):
                return x, max(lst)