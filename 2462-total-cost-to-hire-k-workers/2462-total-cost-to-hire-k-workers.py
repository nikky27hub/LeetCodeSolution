class Solution:
    def totalCost(self, costs: list[int], k: int, candidates: int) -> int:
        left_heap = []
        right_heap = []

        i = 0
        j = len(costs) - 1
        total = 0

        for _ in range(k):

            while len(left_heap) < candidates and i <= j:
                heapq.heappush(left_heap, costs[i])
                i += 1

            while len(right_heap) < candidates and i <= j:
                heapq.heappush(right_heap, costs[j])
                j -= 1

            left = left_heap[0] if left_heap else float('inf')
            right = right_heap[0] if right_heap else float('inf')

            if left <= right:
                total += heapq.heappop(left_heap)
            else:
                total += heapq.heappop(right_heap)

        return total
        