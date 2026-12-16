class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map = {}

        for num in nums:
            freq_map[num] = freq_map.get(num, 0) + 1

        # Sort items by frequency (highest first)
        sorted_items = sorted(freq_map.items(), key=lambda x: x[1], reverse=True)
        
        # Extract only the top k numbers
        results = [num for num, freq in sorted_items[:k]]
        
        return results

        # O(n) space
        # O(nlogn) time