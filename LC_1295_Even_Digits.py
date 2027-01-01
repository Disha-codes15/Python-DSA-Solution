#Problem : Leet Code 1295 - Find Number with Even Number of Digit
#Time Complexity : O(n)
#Space Complexity : O(1)
#METHOD : Optimal Approch using math.log10
from math import log10
class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        evencount = 0

        for num in nums:
            digit=int(log10(num)+1)
            if digit % 2==0:
                evencount+=1
        return evencount
