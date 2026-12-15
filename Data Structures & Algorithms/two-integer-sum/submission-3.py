class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indexedNums = sorted([(num, indx) for indx, num in enumerate(nums)])

        i, j = 0, len(nums) - 1

        while i < j:
            if indexedNums[i][0] + indexedNums[j][0] == target:
                res = [indexedNums[i][1], indexedNums[j][1]]
                res.sort()
                return res
            elif indexedNums[i][0] + indexedNums[j][0] < target:
                i += 1
            elif indexedNums[i][0] + indexedNums[j][0] > target:
                j -= 1
        