class Solution:
    def countVowelSubstrings(self, word: str) -> int:
        substrings = []
        counter=0
        for start in range(len(word)):
            for end in range(start + 1, len(word) + 1):
                substrings.append(word[start:end])
        for i in substrings:
            if sorted("".join(list(set(i))))==sorted("aeiou"):
                counter+=1
        return counter
        