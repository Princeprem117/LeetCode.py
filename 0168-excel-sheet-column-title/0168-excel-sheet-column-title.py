class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        result = []
        
        while columnNumber > 0:
            # Shift to 0-indexed so 0 -> 'A' and 25 -> 'Z'
            columnNumber -= 1
            
            # Extract the rightmost character
            remainder = columnNumber % 26
            result.append(chr(ord('A') + remainder))
            
            # Move to the next position to the left
            columnNumber //= 26
            
        return "".join(reversed(result))