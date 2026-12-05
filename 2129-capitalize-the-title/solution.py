class Solution:
    def capitalizeTitle(self, title: str) -> str:
        string=""
        for word in title.split():
            if len(word)>=3:
                string+=word.capitalize()
                string+=" "
            else:
                string+=word.lower()
                string+=" "
        return string.strip()