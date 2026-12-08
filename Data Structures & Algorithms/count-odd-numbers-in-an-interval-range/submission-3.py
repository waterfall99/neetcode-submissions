class Solution:
    def countOdds(self, low: int, high: int) -> int:
        if low == high:
            return 0 if low % 2 == 0 else 1
        total_numbers = high - low + 1
        if total_numbers % 2 == 0:
            return int(total_numbers / 2)
        else:
            return int(total_numbers) // 2 + 1