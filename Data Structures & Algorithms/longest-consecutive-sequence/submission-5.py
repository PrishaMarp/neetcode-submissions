class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count = set()
        for i in nums:
            count.add(i)
        
        max = 0
        for i in count:
            if (i-1) not in count:
                streak = 1
                while (i + streak) in count:
                    streak+=1
                if streak > max:
                    max = streak
        return max

        