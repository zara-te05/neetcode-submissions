class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        diferencia = 0
        vistos = {}

        for i, numero in enumerate(nums):
    
            diferencia = target - numero
        
            if diferencia in vistos:
                return [vistos[diferencia], i]

            vistos[numero] = i

        return []
