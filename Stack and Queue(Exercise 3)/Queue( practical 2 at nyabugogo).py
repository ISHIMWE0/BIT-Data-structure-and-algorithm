# A queue is implemented using a Python list, where the front is index 0.
bus_queue = []

# --- Enqueue Operations (7 buses queue up) ---
for i in range(1, 8):
    bus_queue.append(f"Bus{i}") 

print(f"Initial Queue: {bus_queue}")

# --- Dequeue Operations (3 buses depart) ---
# 1. Dequeue: Bus1 departs (removes item at index 0)
bus_queue.pop(0) 

# 2. Dequeue: Bus2 departs (removes item at index 0)
bus_queue.pop(0) 

# 3. Dequeue: Bus3 departs (removes item at index 0)
bus_queue.pop(0) 

# --- Result (Peek Operation) ---
if bus_queue:
    # The next bus is the element at index 0
    next_bus = bus_queue[0]
    print(f"Queue after 3 buses depart: {bus_queue}")
    print("The next bus to depart is:", next_bus)
else:
    print("The queue is empty.")