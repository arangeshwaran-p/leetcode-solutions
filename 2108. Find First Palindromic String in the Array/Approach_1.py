class Solution:
    def firstPalindrome(self, words: list[str]) -> str:
        for word in words:
            l=len(word)
            if word[0]==word[-1]:
                flag=True
                for i in range(l//2):
                    if word[i]!=word[-i-1]:
                        flag=False
                        break
                        
                if flag:
                    return word

        return ''