# Problem: LeetCode 2520 - Counr The Digits That Divide a number
# Time Complexity : O(log10(num))---> Loop runs once for each digit in the number
# Space Complexity : O(1)---> Use only fixed variables(temp,count,digit)

class Solution:
    def countDigits(self, num: int) -> int:
        temp = num
        count = 0
        while temp > 0:
            digit = temp % 10
            if num % digit == 0:
                count +=1
            temp = temp//10
        return count
