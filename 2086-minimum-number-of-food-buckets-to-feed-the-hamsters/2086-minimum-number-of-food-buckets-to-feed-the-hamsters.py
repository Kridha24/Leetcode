class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0

        while i < n:
            if hamsters[i] == 'H':
                # Greedy choice: place bucket on the right to potentially feed i + 2
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    i += 3  # Skip i + 1 (bucket) and i + 2 (already fed if 'H')
                # Fallback: place bucket on the left
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    i += 1
                # Neither side is empty
                else:
                    return -1
            else:
                i += 1

        return buckets