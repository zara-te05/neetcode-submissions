class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        repetidos = {}

        for numero in nums:
            if numero in repetidos:
                repetidos[numero] += 1
            else:
                repetidos[numero] = 1
        
        resultado = sorted(
            repetidos,
            key = repetidos.get,
            reverse = True
        )

        return resultado[:k]
        