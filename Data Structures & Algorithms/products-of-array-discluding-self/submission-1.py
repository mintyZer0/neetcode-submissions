class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]: 
        prefix_prod: List[int] = self.prod_prefix(nums)
        prefix = 1
        output: List[int] = []
        for i in range(len(nums) - 1, -1, -1):
            prefix_prod[i] *= prefix
            prefix = nums[i] * prefix
        return prefix_prod
    #get prefix products then multiply with postfix directly
    def prod_prefix(self, nums: List[int]) -> List[int]:
        prod = [1]
        prefix = 1
        for i in nums[:-1]:
            prod.append(prefix * i)
            prefix = i * prefix
        return prod
            

            
