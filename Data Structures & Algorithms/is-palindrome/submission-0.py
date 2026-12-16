class Solution:
    def isPalindrome(self, s: str) -> bool:
        newStr = ""
        for c in s:
            if c.isalnum():
                newStr += c.lower()
        for i in range(int(len(newStr)/2)):
            print(newStr[i], "and ", newStr[-i-1])
            if newStr[i] != newStr[-i-1]:
                return False
        return True