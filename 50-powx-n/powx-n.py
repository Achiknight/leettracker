class Solution:
    def myPow(self, x: float, n: int) -> float:
        def func(x,n):
            if n == 0:
                return 1
            elif n%2 == 0:
                return self.myPow(x*x,n//2)
            else:
                return x*self.myPow(x*x,(n-1)//2)
        

        f = func(x,abs(n))
        return float(f) if n>=0 else 1/f