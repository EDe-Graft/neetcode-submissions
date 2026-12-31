class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        
        s = set(nums)
        seen = defaultdict(bool)

        #for every num verify if it is a part of the longest consecutive sequence
        res, i = 1, 0
        for i in range(len(nums)):
            currNum, currMax = nums[i], 1
            if seen[currNum] == True:
                continue

            #check if its previous and next number exist
            prevNum, nextNum = currNum - 1, currNum + 1
            while prevNum in s or nextNum in s:
                #exclude already checked numbers using the seen dictionary
                seen[currNum] = True
                if prevNum in s:
                    currMax += 1
                    seen[prevNum] = True
                    prevNum -= 1
                if nextNum in s:
                    currMax += 1
                    seen[nextNum] = True
                    nextNum += 1

            res = max(res, currMax)

        return res
