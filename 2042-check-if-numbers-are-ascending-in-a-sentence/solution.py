class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        import numpy as np
        lst = []
        for i in s.split():
            if i.isdigit():
                lst.append(int(i))
        return all(x < y for x, y in zip(lst, lst[1:]))