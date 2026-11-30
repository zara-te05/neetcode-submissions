class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicados = len(nums) != len(set(nums))
        return duplicados
        