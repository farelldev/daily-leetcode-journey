class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        is_negative = x < 0
        x = abs(x)

        limit = 2147483648 if is_negative else 2147483647

        while x:
            last = x % 10

            if res > limit // 10 or (res == limit // 10 and last > limit % 10):
                return 0

            res = res * 10 + last
            x //= 10

        return -res if is_negative else res