from collections import Counter

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        # Count the amount of times an element shows up in an array
        counter = Counter(nums)

        # Loop through the values in the hash map counter
        for val in counter.values():
            # If the value is greater than 1 then there was a duplicate
            if val > 1:
                # return true for duplicate
                return True

        # return false if no duplicate
        return False

        