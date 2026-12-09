class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        start = 0
        end = len(numbers)-1
        answer = []

        while start != end:
            if (numbers[start] + numbers[end]) > target:
                end-=1
            elif (numbers[start] + numbers[end]) < target:
                start+=1
            else:
                answer.append(start+1)
                answer.append(end+1)
                return answer
        