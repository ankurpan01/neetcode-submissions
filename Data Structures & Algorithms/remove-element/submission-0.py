class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        self.nums = nums
        self.val = val
        targetList = []

        for i in range(len(nums)):
            if nums[i] != val:
                targetList.append(nums[i])
        
        for i in range(len(targetList)):
            nums[i] = targetList[i]

        k = len(targetList)
        return k