class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:

        # initialize an empty array
        ans = []
        
        # index for double the size of array
        for i in range(len(nums) * 2):

            # append the numbers to the ans array and when get to length of ans array use modulo to index back to start
            ans.append(nums[i % len(nums)])

        # Return array
        return ans
        