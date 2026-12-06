class SmallestInfiniteSet:

    def __init__(self):
        self.curr = 1
        self.heap = []
        self.s = set()
        

    def popSmallest(self) -> int:
        if self.heap:
            num = heapq.heappop(self.heap)
            self.s.remove(num)
            return num

        num = self.curr
        self.curr += 1
        return num
        

    def addBack(self, num: int) -> None:
        if num < self.curr and num not in self.s:
            heapq.heappush(self.heap, num)
            self.s.add(num)

        


# Your SmallestInfiniteSet object will be instantiated and called as such:
# obj = SmallestInfiniteSet()
# param_1 = obj.popSmallest()
# obj.addBack(num)