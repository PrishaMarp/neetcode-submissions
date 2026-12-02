class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}
        
        for i in strs:
            count = [0]*26
            for j in i:
                count[ord(j)-ord('a')]+=1
            if tuple(count) in result:
                result[tuple(count)].append(i)
            else:
                result[tuple(count)] = [i]
        answer = []
        for j in result.values():
            answer.append(j)
        return answer


                

        