from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if the length is not the same then return false
        if len(s) != len(t):
            return False
        
        # use the counter to get the frequency of characters in string
        freq_s = Counter(s)
        freq_t = Counter(t)

        # for each character subtract frequency of character in freq of t from freq of s
        for key, val in freq_s.items():
            freq_t[key] -= val

        # confirm if not anagram
        for val in freq_t.values():
            if val > 0:
                return False

        # both strings are anagram
        return True
        