class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anag_dict = defaultdict(list)
        for s in strs:
            key = "".join(sorted(s))
            anag_dict[key].append(s)

        return list(anag_dict.values())

        # O(m * nlogn) space
        # O(m*n) time