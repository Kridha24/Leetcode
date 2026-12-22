class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - ord('a')] += 1
        cnt.sort()
        limit = max(0, 26 - k)
        return sum(cnt[:limit])