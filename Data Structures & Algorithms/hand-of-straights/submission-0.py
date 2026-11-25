class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize !=0:
            return False

        # Count frequency of each card
        count = collections.Counter(hand)
        
        # Min-Heap to easily retrieve the smallest available card
        min_heap = list(count.keys())
        heapq.heapify(min_heap)

        while min_heap:
            first = min_heap[0]  # Smallest available card

            # If this card was already completely used up, pop and continue
            if count[first] == 0:
                heapq.heappop(min_heap)
                continue

            # Try to form a group of size `groupSize` starting from `first`
            for i in range(first, first + groupSize):
                if count[i] == 0:
                    return False  # Missing required consecutive card
                count[i] -= 1

        return True
        