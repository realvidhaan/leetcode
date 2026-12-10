class Solution:
    def alternateDigitSum(self, n: int) -> int:
        lst=[]
        lst1=[]
        for i in str(n):
            lst.append(int(i))
        for j, x in enumerate(lst):
            if j%2==0:
                lst1.append(x)
            elif j%2!=0:
                lst1.append(-x)
        return sum(lst1)
            