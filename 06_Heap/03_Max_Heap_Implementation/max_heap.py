
class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        self.heapify_up(len(self.heap) - 1)

    def heapify_up(self, index):
        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index] > self.heap[parent]:
                self.heap[index], self.heap[parent] = (
                    self.heap[parent], self.heap[index]
                )
                index = parent
            else:
                break

    def get_max(self):
        if not self.heap:
            return None
        return self.heap[0]

    def delete_max(self):
        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        maximum = self.heap[0]
        self.heap[0] = self.heap.pop()
        self.heapify_down(0)

        return maximum

    def heapify_down(self, index):
        n = len(self.heap)

        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            largest = index

            if left < n and self.heap[left] > self.heap[largest]:
                largest = left

            if right < n and self.heap[right] > self.heap[largest]:
                largest = right

            if largest == index:
                break

            self.heap[index], self.heap[largest] = (
                self.heap[largest], self.heap[index]
            )
            index = largest


# Testing
max_heap = MaxHeap()

for value in [40, 20, 70, 10, 50]:
    max_heap.insert(value)

print("Heap:", max_heap.heap)
print("Maximum:", max_heap.get_max())
print("Deleted:", max_heap.delete_max())
print("Heap after deletion:", max_heap.heap)
