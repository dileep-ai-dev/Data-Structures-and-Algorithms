
import heapq


class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:

        max_heap = [-num for num in nums]
        heapq.heapify(max_heap)

        kth_largest = 0

        for _ in range(k):
            kth_largest = heapq.heappop(max_heap)

        return -kth_largest


# Local testing
if __name__ == "__main__":
    solution = Solution()

    nums = [3, 2, 1, 5, 6, 4]
    k = 2

    print(solution.findKthLargest(nums, k))  # 5
