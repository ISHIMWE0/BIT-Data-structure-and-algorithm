 # Initialize a stack (using a Python list) for MoMo steps
momo_stack = []

# --- Push Operations (Steps are added) ---
momo_stack.append("Dial Code")
momo_stack.append("Enter PIN")
momo_stack.append("Confirm") # Last-In

print(f"Initial Stack: {momo_stack}")

# --- Pop Operation (Undo last step) ---
# Pop removes the last item added, which is "Confirm"
undone_step = momo_stack.pop() 

# --- Result (Remaining Steps) ---
if momo_stack:
    print(f"Undone Step (Popped): {undone_step}")
    print(f"Remaining steps after undoing: {momo_stack}")
else:
    print("The stack is empty.")

 