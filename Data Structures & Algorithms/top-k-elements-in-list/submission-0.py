class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for i in nums:
            if i in count:
                count[i]+=1
            else:
                count[i] = 1
        
        buckets = []
        for i in range(len(nums)):
            buckets.append([])
        for i,j in count.items():
            buckets[j-1].append(i)
        
        answer = []
        for i in range(len(nums) - 1, -1, -1):
            for j in buckets[i]:
                answer.append(j)
                k -= 1
                if k == 0:
                    return answer
                    
        return answer



        