class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)

        # left[i]: longest arithmetic subarray ending at i
        left = [1] * n
        left[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        # right[i]: longest arithmetic subarray starting at i
        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        ans = max(left)

        for i in range(n):
            # Case 1: Extend the arithmetic subarray ending at i - 1
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Case 2: Extend the arithmetic subarray starting at i + 1
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)

            # Case 3: Bridge nums[i - 1] and nums[i + 1]
            if 0 < i < n - 1 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2

                left_len = left[i - 1] if (i >= 2 and nums[i - 1] - nums[i - 2] == d) else 1
                right_len = right[i + 1] if (i <= n - 3 and nums[i + 2] - nums[i + 1] == d) else 1

                ans = max(ans, left_len + 1 + right_len)

        return ans