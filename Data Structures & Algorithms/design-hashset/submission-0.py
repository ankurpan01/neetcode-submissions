class MyHashSet:

    def __init__(self):
        self.hashSet = []

    def add(self, key: int) -> None:
        self.key = key
        self.hashSet.append(key)
        self.hashSet = set(self.hashSet)
        self.hashSet = list(self.hashSet)

    def remove(self, key: int) -> None:
        self.key = key
        for i in range(len(self.hashSet)):
            if self.hashSet[i] == key:
                self.hashSet.pop(i)
                break  

    def contains(self, key: int) -> bool:
        self.key = key
        for i in range(len(self.hashSet)):
            if self.hashSet[i] == key:
                return True
        return False
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)