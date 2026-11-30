class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        vistos = {}

        for palabra in strs:
            clave = "".join(sorted(palabra))

            if clave not in vistos:
                vistos[clave] = []
            
            vistos[clave].append(palabra)
        
        return list(vistos.values())
        
        