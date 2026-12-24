class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dictCounter = {}
        dictCounter2 = {}

        for char in s:
            dictCounter[char] = 1 + dictCounter.get(char, 0)

        for char in t:
            dictCounter2[char] = 1 + dictCounter2.get(char, 0)
        
        if dictCounter == dictCounter2:
            return True
        else:
            return False