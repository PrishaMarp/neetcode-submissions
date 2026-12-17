class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums == []:
            return 0
        nums.sort()
        max = 0
        count = 1
        for i in range(0,len(nums)-1):
            if nums[i+1] == nums[i] + 1:
                count+=1
            elif nums[i+1] != nums[i]:
                if count > max:
                    max = count
                count = 1
        if count > max:
            max = count
        return max