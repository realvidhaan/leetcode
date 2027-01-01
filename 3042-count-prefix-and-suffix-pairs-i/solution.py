class Solution:
    def countPrefixSuffixPairs(self, words: List[str]) -> int:
        counter=0
        for i in list(combinations(words, 2)):
            if i[1].startswith(i[0]) and i[1].endswith(i[0]):
                counter+=1
        return counter