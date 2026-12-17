class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        answer = []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            target = -nums[i]
            start = i+1
            end = len(nums)-1

            while start < end:
                if (nums[start] + nums[end]) > target:
                    end -=1
                elif (nums[start] + nums[end]) < target:
                    start +=1
                else:
                    answer.append([nums[i],nums[start],nums[end]])
                    start +=1
                    end -=1
                    while start < end and nums[start] == nums[start - 1]:
                        start += 1
        return answer

        