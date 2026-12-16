class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq_map1 = {}
        freq_map2 = {}
        for c1 in s:
            freq_map1[c1] = freq_map1.get(c1, 0) + 1

        for c2 in t:
            freq_map2[c2] = freq_map2.get(c2, 0) + 1

        return freq_map1 == freq_map2

        # O(n + m) space
        # O(n) time