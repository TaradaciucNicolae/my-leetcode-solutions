class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
    
        def count(x): 
            # Count individual multiples up to x using integer division.
            a_nr_div = x // a
            b_nr_div = x // b
            c_nr_div = x // c

            # Count common multiples for each pair.
            ab_nr_div = x // lcm(a,b)  
            bc_nr_div = x // lcm(b,c)   # LCM (Least Common Multiple) is the smallest positive integer divisible by both numbers.
            ac_nr_div = x // lcm(a,c)   # Example: lcm(2, 3) = 6

            # Count common multiples of all three divisors. (We're gonna add back triple intersections to correct over-subtraction)
            abc_nr_div = x // lcm(a,b,c)

            return (a_nr_div + b_nr_div + c_nr_div) - (ab_nr_div + bc_nr_div + ac_nr_div) + (abc_nr_div)

        left = 1
        right = 2 * 10**9

        while left < right:
            mid = (left + right) // 2

            ugly_count = count(mid)

            if ugly_count < n:

                left = mid + 1
            else:
                right = mid

        
        return left
