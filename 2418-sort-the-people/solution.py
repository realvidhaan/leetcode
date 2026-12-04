class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        lst=[]
        for i in sorted(list(zip(names, heights)), key=lambda x: x[1], reverse=True):
            lst.append(i[0])
        return lst