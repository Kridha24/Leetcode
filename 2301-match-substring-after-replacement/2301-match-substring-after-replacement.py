
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        mp = {}

        for old, new in mappings:
            if old not in mp:
                mp[old] = set()
            mp[old].add(new)

        for i in range(len(s) - len(sub) + 1):
            match = True

            for j in range(len(sub)):
                if s[i + j] != sub[j]:
                    if s[i + j] not in mp.get(sub[j], set()):
                        match = False
                        break

            if match:
                return True

        return False
