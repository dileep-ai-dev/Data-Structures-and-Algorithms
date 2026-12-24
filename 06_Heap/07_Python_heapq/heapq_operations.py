
import heapq

numbers = [40, 10, 30, 5, 20, 15]

# Convert list into Min Heap
heapq.heapify(numbers)
print("Min Heap:", numbers)

# Insert element
heapq.heappush(numbers, 2)
print("After Push:", numbers)

# Remove smallest element
smallest = heapq.heappop(numbers)
print("Popped:", smallest)

# Push and pop
result = heapq.heappushpop(numbers, 25)
print("Push Pop Result:", result)

# Largest and smallest elements
print("Largest 3:", heapq.nlargest(3, numbers))
print("Smallest 3:", heapq.nsmallest(3, numbers))
