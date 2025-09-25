# A queue is implemented using a Python list, where the front is index 0.
patient_queue = []

# --- Enqueue Operations (5 patients join the queue) ---
patient_queue.append("Patient1") # First-In
patient_queue.append("Patient2")
patient_queue.append("Patient3")
patient_queue.append("Patient4")
patient_queue.append("Patient5") # Last-In

print(f"Initial Queue: {patient_queue}")

# --- Dequeue Operations (2 patients are served) ---
# 1. Dequeue: Removes the item at index 0 ("Patient1")
patient_queue.pop(0) 

# 2. Dequeue: Removes the new item at index 0 ("Patient2")
patient_queue.pop(0) 

# --- Result (Peek Operation) ---
if patient_queue:
    # The patient at the front is the element at index 0
    front_patient = patient_queue[0]
    print(f"Queue after 2 patients served: {patient_queue}")
    print("The patient at the front is:", front_patient)
else:
    print("The queue is empty.")