class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = {}

        for i in s:
            if i in count:
                count[i] += 1
            else:
                count[i] = 1

        for i in t:
            if i in count:
                count[i] -= 1
            else:
                return False
        print(count)
        for i in count:
            if count.get(i) != 0:
                return False
        return True

        