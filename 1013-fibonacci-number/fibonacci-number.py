class Solution:
    def fib(self, n: int) -> int:
        #dp for the next combination 
        f = [0] * (n+1)
        #dp: f(0), f(1), f(2), f(3)
        f[0] = 0
        if n >= 1:
            f[1] = 1
        for i in range(2, n+1):
            f[i] = f[i-2] + f[i-1]
        return f[n]
        