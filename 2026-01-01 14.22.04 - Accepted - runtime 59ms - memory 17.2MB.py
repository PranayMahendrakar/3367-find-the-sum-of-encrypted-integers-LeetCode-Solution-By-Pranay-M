class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        def encrypt(n):
            s = str(n)
            max_digit = max(s)
            return int(max_digit * len(s))
        
        return sum(encrypt(n) for n in nums)