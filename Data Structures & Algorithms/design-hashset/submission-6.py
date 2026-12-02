class MyHashSet:

    def __init__(self):
        self.lista = []

    def add(self, key: int) -> None:
        if key not in self.lista:
            self.lista.append(key)


    def remove(self, key: int) -> None:
        if key in self.lista:
            self.lista.remove(key)

    def contains(self, key: int) -> bool:
        for val in self.lista:
            if key == val:
                return True
        return False        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)