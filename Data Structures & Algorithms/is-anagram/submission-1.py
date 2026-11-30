class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
      
        if len(s) != len(t):
                return False
        
        conteo = {}

        for letra1 in s:
            conteo[letra1] = conteo.get(letra1, 0) + 1

        for letra2 in t:
            if letra2 in conteo:
                conteo[letra2] -= 1
                
                if conteo[letra2] < 0:
                    return False
            else:
             
                return False

        return True
          
        
            