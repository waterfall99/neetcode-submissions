class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = nums.copy()
        numscopy = nums.copy()
        for i in numscopy:
            ans.append(i)
        return ans