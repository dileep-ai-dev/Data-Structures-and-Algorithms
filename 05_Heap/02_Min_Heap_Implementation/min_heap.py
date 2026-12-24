
class MinHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        self.heapify_up(len(self.heap) - 1)

    def heapify_up(self, index):
        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index] < self.heap[parent]:
                self.heap[index], self.heap[parent] = (
                    self.heap[parent], self.heap[index]
                )
                index = parent
            else:
                break

    def get_min(self):
        if not self.heap:
            return None
        return self.heap[0]

    def delete_min(self):
        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        minimum = self.heap[0]
        self.heap[0] = self.heap.pop()
        self.heapify_down(0)

        return minimum

    def heapify_down(self, index):
        n = len(self.heap)

        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index

            if left < n and self.heap[left] < self.heap[smallest]:
                smallest = left

            if right < n and self.heap[right] < self.heap[smallest]:
                smallest = right

            if smallest == index:
                break

            self.heap[index], self.heap[smallest] = (
                self.heap[smallest], self.heap[index]
            )
            index = smallest

    def is_empty(self):
        return len(self.heap) == 0

    def size(self):
        return len(self.heap)


# Testing
min_heap = MinHeap()

for value in [40, 20, 30, 10, 50]:
    min_heap.insert(value)

print("Heap:", min_heap.heap)
print("Minimum:", min_heap.get_min())
print("Deleted:", min_heap.delete_min())
print("Heap after deletion:", min_heap.heap)
print("Size:", min_heap.size())
