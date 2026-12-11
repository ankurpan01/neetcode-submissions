class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        self.nums = nums

        setNum = set(nums)

        if len(nums) == len(setNum):
            return False
        else:
            return True
