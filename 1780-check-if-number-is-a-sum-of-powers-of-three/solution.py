class Solution:
    def checkPowersOfThree(self, n: int) -> bool:
        import numpy as np
        return '2' not in np.base_repr(n, base=3)