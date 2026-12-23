class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        total = 0
        current = 0

        for i in range(len(s)):
            ch = s[i]
            prev = last.get(ch, -1)
            current += i - prev
            total += current
            last[ch] = i
        return total