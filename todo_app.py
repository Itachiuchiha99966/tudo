import tkinter as tk
from tkinter import messagebox

# Creating the main application window
window = tk.Tk()
window.title("DataFlair Python To-Do List APP")
window.geometry("400x450")  # Set reasonable window size
window.resizable(False, False)

# Frame widget to hold the listbox and the scrollbar
frame_task = tk.Frame(window)
frame_task.pack(pady=10)

# Listbox to hold to-do items
listbox_task = tk.Listbox(
    frame_task,
    bg="black",
    fg="white",
    height=15,
    width=45,
    font=("Helvetica", 11),
    selectbackground="#4a4a4a"
)
listbox_task.pack(side=tk.LEFT, fill=tk.BOTH)

# Scrollbar for listbox in case items exceed window size
scrollbar_task = tk.Scrollbar(frame_task)
scrollbar_task.pack(side=tk.RIGHT, fill=tk.BOTH)

# Link Listbox and Scrollbar together
listbox_task.config(yscrollcommand=scrollbar_task.set)
scrollbar_task.config(command=listbox_task.yview)


def entertask():
    """Opens a pop-up window (Toplevel) to take new task input."""
    def add():
        input_text = entry_task.get(1.0, "end-1c").strip()
        if input_text == "":
            messagebox.showwarning(title="Warning!", message="Please enter some text.")
        else:
            listbox_task.insert(tk.END, input_text)
            root1.destroy()

    root1 = tk.Toplevel(window)
    root1.title("Add Task")
    root1.geometry("350x150")
    
    label_prompt = tk.Label(root1, text="Enter Task Description:", font=("Helvetica", 10))
    label_prompt.pack(pady=5)

    entry_task = tk.Text(root1, width=35, height=3, font=("Helvetica", 10))
    entry_task.pack(pady=5)
    entry_task.focus_set()

    button_temp = tk.Button(root1, text="Add Task", width=15, command=add)
    button_temp.pack(pady=5)


def deletetask():
    """Deletes the currently selected task from the Listbox."""
    try:
        selected = listbox_task.curselection()
        if not selected:
            messagebox.showwarning(title="Warning!", message="Please select a task to delete.")
            return
        listbox_task.delete(selected[0])
    except Exception as e:
        messagebox.showerror(title="Error", message=str(e))


def markcompleted():
    """Marks the selected task as completed with a checkmark."""
    try:
        marked = listbox_task.curselection()
        if not marked:
            messagebox.showwarning(title="Warning!", message="Please select a task to mark as completed.")
            return
        
        index = marked[0]
        task_text = listbox_task.get(index)
        
        # Check if already marked as completed
        if task_text.endswith(" ✔"):
            messagebox.showinfo(title="Info", message="Task is already marked as completed.")
            return

        task_text_updated = task_text + " ✔"
        
        # Replace the item in the listbox
        listbox_task.delete(index)
        listbox_task.insert(index, task_text_updated)
    except Exception as e:
        messagebox.showerror(title="Error", message=str(e))


# Action Buttons
entry_button = tk.Button(
    window,
    text="Add task",
    width=40,
    font=("Helvetica", 10, "bold"),
    bg="#2196F3",
    fg="white",
    command=entertask
)
entry_button.pack(pady=5)

delete_button = tk.Button(
    window,
    text="Delete selected task",
    width=40,
    font=("Helvetica", 10, "bold"),
    bg="#F44336",
    fg="white",
    command=deletetask
)
delete_button.pack(pady=5)

mark_button = tk.Button(
    window,
    text="Mark as completed",
    width=40,
    font=("Helvetica", 10, "bold"),
    bg="#4CAF50",
    fg="white",
    command=markcompleted
)
mark_button.pack(pady=5)

# Start main event loop
window.mainloop()
