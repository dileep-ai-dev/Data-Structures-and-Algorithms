
import heapq

tasks = [
    (3, "Submit assignment"),
    (1, "Fix production bug"),
    (2, "Attend meeting"),
    (4, "Read documentation")
]

priority_queue = []

# Insert tasks
for task in tasks:
    heapq.heappush(priority_queue, task)

# Process tasks by priority
while priority_queue:
    task = heapq.heappop(priority_queue)
    print(task)
