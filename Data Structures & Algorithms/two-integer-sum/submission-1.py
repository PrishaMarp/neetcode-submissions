class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count = {}  

        for i, j in enumerate(nums):
            if target - j in count:
                return [count[target - j], i]
            count[j] = i
    
        