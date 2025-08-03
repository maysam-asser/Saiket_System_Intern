import customtkinter as ctk

#theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

# main window
root = ctk.CTk()
root.geometry("500x600")
root.title("To-Do App")

# layout flexiblty 
root.grid_rowconfigure(3, weight=1)
root.grid_columnconfigure(0, weight=1)

class Task:
 def __init__(self, description):
  self.description = description
  self.completed = False
 def __str__(self):
  return ("✅ " if self.completed else "☐ ") + self.description

task_list = []

# update task box
def refresh_tasks():
 textbox.configure(state="normal")
 textbox.delete("1.0", "end")
 for i,t in enumerate(task_list):
  textbox.insert("end", f"{i+1}. {str(t)}\n")
 textbox.configure(state="disabled")

def add():
    task=entry.get()
    if task!="":
     task_list.append(Task(task))
     entry.delete(0,"end")
     refresh_tasks()

# mark task as done by its num.
def done():
 try:
     i=int(index_input.get())-1
     if i>=0 and i<len(task_list):
      task_list[i].completed=True
      refresh_tasks()
     index_input.delete(0,"end")
 except:
  pass  

# delete task by its num. 
def delete():
 try:
  i=int(index_input.get())-1
  if i>=0 and i<len(task_list):
   task_list.pop(i)
   refresh_tasks()
  index_input.delete(0,"end")
 except:
  pass


label = ctk.CTkLabel(root, text="My To-Do List", font=ctk.CTkFont(size=18, weight="bold"))
label.grid(row=0,column=0, padx=10,pady=(10, 5),sticky="ew")

entry = ctk.CTkEntry(root, placeholder_text="Type your task here...")
entry.grid(row=1, column=0, padx=10, pady=5, sticky="ew")

index_input =ctk.CTkEntry(root,placeholder_text="Task number (for done/delete)")
index_input.grid(row=2,column=0, padx=10,pady=5,sticky="ew")

textbox = ctk.CTkTextbox(root)
textbox.grid(row=3, column=0, padx=10, pady=10, sticky="nsew")
textbox.configure(state="disabled")

btn_frame=ctk.CTkFrame(root)
btn_frame.grid(row=4, column=0, pady=(0, 10), padx=10, sticky="ew")
btn_frame.grid_columnconfigure((0,1,2),weight=1)

btn_add=ctk.CTkButton(btn_frame, text="Add", command=add)
btn_add.grid(row=0,column=0, padx=5,sticky="ew")

btn_done=ctk.CTkButton(btn_frame, text="Done", command=done)
btn_done.grid(row=0,column=1, padx=5,sticky="ew")

btn_del=ctk.CTkButton(btn_frame, text="Delete", command=delete)
btn_del.grid(row=0,column=2, padx=5,sticky="ew")

# running the app
root.mainloop()
