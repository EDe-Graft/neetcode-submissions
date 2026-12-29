class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixArr, postfixArr = [1] * len(nums), [1] * len(nums) 

        prefixProd, postfixProd = 1, 1        
        j = len(nums) - 1
        for i in range(len(nums)):
            #update prefixArr
            prefixArr[i] = prefixProd
            prefixProd *= nums[i]

            #update postfixArr
            postfixArr[j] = postfixProd
            postfixProd *= nums[j]
            #shift right pointer
            j -= 1

        return [prefixArr[i] * postfixArr[i] for i in range(len(nums))]
