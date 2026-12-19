class Solution:
    def reverse(self, x: int) -> int:
        #reverse a string for the integer
        #first we need to revert it to the string, then loop reverse then add it to the new string, convert back to the integer 
        #instead of that, we will use mod by 10^x so that we can get the last integer 
        is_negative = False
        if x < 0:
            is_negative = True
            x *= -1

        res = 0
        while x > 0:
            digit = x % 10
            x //= 10
            if (res > (2 ** 31 - 1) // 10) or (res == (2 ** 31 - 1) // 10 and digit > 7):
                return 0
            res = (res * 10) + digit

        return -res if is_negative else res
                