class Solution:
    def canAliceWin(self, n: int) -> bool:

        step = 10
        win = True

        while n >= 0:
            n -= step
            step -= 1

            win = not win

        return win
