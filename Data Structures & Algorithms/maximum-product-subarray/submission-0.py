class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        # Initialize our global max, and the running max/min with the first element
        global_max = nums[0]
        current_max = nums[0]
        current_min = nums[0]
        
        for i in range(1, len(nums)):
            x = nums[i]
            
            # If x is negative, current_max and current_min will swap roles when multiplied.
            # We can either swap them beforehand or just compute all three possibilities:
            possible_1 = x
            possible_2 = current_max * x
            possible_3 = current_min * x
            
            current_max = max(possible_1, possible_2, possible_3)
            current_min = min(possible_1, possible_2, possible_3)
            
            # Update the best product we've seen anywhere in the array
            global_max = max(global_max, current_max)
            
        return global_max