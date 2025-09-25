# UR student operations using a stack (Python list)
lecture_stack = []

# Push lecture notes onto the stack (LIFO)
lecture_stack.append("Lecture1")
lecture_stack.append("Lecture2")
lecture_stack.append("Lecture3")
# Stack state: ["Lecture1", "Lecture2", "Lecture3"]

print(f"Initial Stack: {lecture_stack}")

# Pop two lectures (removes "Lecture3" then "Lecture2")
lecture_stack.pop()
lecture_stack.pop()
# Stack state: ["Lecture1"]

# Check which lecture is on top of the stack (the last item in the list)
if lecture_stack:
    top_lecture = lecture_stack[-1]
    print(f"Stack after two pops: {lecture_stack}")
    print("The lecture on top of the stack is:", top_lecture)
else:
    print("The stack is empty.")