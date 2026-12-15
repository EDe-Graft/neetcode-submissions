class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = defaultdict(int)

        for num in nums:
            if count[num] == 0:
                count[num] += 1
            else:
                return True
        
        return False 

         