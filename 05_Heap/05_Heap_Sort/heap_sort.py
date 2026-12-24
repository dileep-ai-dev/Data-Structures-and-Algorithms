
def heapify_down(arr, n, index):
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


def heap_sort(arr):
    n = len(arr)

    # Build Max Heap
    for i in range((n // 2) - 1, -1, -1):
        heapify_down(arr, n, i)

    # Extract maximum elements
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        heapify_down(arr, end, 0)

    return arr


# Testing
numbers = [90, 40, 70, 10, 50, 20, 60]

print("Sorted Array:", heap_sort(numbers))
