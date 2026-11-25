class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        # Step 1: Record the last occurrence of each character
        last_seen = {char: idx for idx, char in enumerate(s)}
        
        result = []
        start = 0
        max_last_idx = 0
        
        # Step 2 & 3: Scan through and greedy-cut partitions
        for i, char in enumerate(s):
            max_last_idx = max(max_last_idx, last_seen[char])
            
            # Current index reaches the furthest required boundary
            if i == max_last_idx:
                result.append(i - start + 1)
                start = i + 1  # Reset start for the next partition
                
        return result