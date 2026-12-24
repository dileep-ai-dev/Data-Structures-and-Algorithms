
def heapify_down_min(arr, index):
    n = len(arr)

    while True:
        left = 2 * index + 1
        right = 2 * index + 2
        smallest = index

        if left < n and arr[left] < arr[smallest]:
            smallest = left

        if right < n and arr[right] < arr[smallest]:
            smallest = right

        if smallest == index:
            break

        arr[index], arr[smallest] = arr[smallest], arr[index]
        index = smallest


def build_min_heap(arr):
    n = len(arr)

    for i in range((n // 2) - 1, -1, -1):
        heapify_down_min(arr, i)

    return arr


def heapify_down_max(arr, index):
    n = len(arr)

    while True:
        left = 2 * index + 1
        right = 2 * index + 2
        largest = index

        if left < n and arr[left] > arr[largest]:
            largest = left

        if right < n and arr[right] > arr[largest]:
            largest = right

        if largest == index:
            break

        arr[index], arr[largest] = arr[largest], arr[index]
        index = largest


def build_max_heap(arr):
    n = len(arr)

    for i in range((n // 2) - 1, -1, -1):
        heapify_down_max(arr, i)

    return arr


# Testing
numbers = [90, 40, 70, 10, 50, 20, 60]

print("Min Heap:", build_min_heap(numbers.copy()))
print("Max Heap:", build_max_heap(numbers.copy()))
