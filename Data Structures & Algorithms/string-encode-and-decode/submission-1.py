class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        kraj_reci = "@"
        kraj_slova = "_"
        for rec in strs:
            for slovo in rec:
                s = s + str(ord(slovo) - ord('a')) + kraj_slova
            s+=kraj_reci
        return s



    def decode(self, s: str) -> List[str]:
        kraj_reci = "@"
        kraj_slova = "_"
        lista = []
        broj = ""
        slovo = ""
        rec = ""
        for slovo in s:
            if slovo == "@":
                lista.append(rec)
                rec = ""
            elif slovo == "_":
                slovo = chr(int(broj) + ord('a'))
                rec+=slovo
                broj = ""
            else:
                broj+=slovo
        return lista