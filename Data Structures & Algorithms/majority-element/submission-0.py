class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        self.nums = nums
        nums.sort()
        groupedList = []

        for i in range(len(nums)):
            if not groupedList or (nums[i] != nums[i-1]):
                groupedList.append([nums[i]])
            else:
                groupedList[-1].append(nums[i])
        
        for j in range(len(groupedList)):
            if (len(groupedList[j])) > (abs(len(nums)//2)):
                return groupedList[j][0]
        