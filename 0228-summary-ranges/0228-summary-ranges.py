class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        ranges = []
        n = len(nums)
        i = 0
        
        while i < n:
            start = nums[i]
            
            # Expand the current range as long as the next number is consecutive
            while i + 1 < n and nums[i + 1] == nums[i] + 1:
                i += 1
            
            # Format the range based on whether it contains one or multiple numbers
            if start == nums[i]:
                ranges.append(str(start))
            else:
                ranges.append(f"{start}->{nums[i]}")
                
            i += 1
            
        return ranges