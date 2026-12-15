from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
    
        hash_table = defaultdict(int)

        for idx, num in enumerate(nums):
            diff = target - num

            if diff in hash_table.keys():
                return[hash_table[diff], idx]

            hash_table[num] = idx
        