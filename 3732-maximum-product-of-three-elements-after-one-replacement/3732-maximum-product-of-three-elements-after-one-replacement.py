class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        LIMIT = 10**5
        
        max1 = max2 = float('-inf')
        min1 = min2 = float('inf')
        
        for x in nums:
            # Track two largest
            if x > max1:
                max2 = max1
                max1 = x
            elif x > max2:
                max2 = x
                
            # Track two smallest
            if x < min1:
                min2 = min1
                min1 = x
            elif x < min2:
                min2 = x
                
        return max(
            max1 * max2 * LIMIT,
            min1 * min2 * LIMIT,
            min1 * max1 * (-LIMIT)
        )