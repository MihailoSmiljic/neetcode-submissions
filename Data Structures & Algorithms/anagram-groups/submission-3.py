class Solution:
    def napraviKljuc(self, rec:str) -> str:
        niz = [0] * 26
        for slovo in rec:
            broj = ord(slovo) - ord('a')
            niz[broj]+=1
        return str(niz)
    
    
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mapa = defaultdict(list)
        for rec in strs:
            kljuc = self.napraviKljuc(rec)
            mapa[kljuc].append(rec)

        novaLista = []
        for val in mapa.values():
            novaLista.append(val)

        return novaLista
