class Solution:
    def splitNum(self, num: int) -> int:
        num1=[]
        num2=[]
        for i, j in enumerate(sorted(str(num))):
            if i%2==0:
                num1.append(j)
            else:
                num2.append(j)
        return int("".join(num1))+ int("".join(num2))