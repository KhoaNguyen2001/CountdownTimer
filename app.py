import tkinter as tk

tk_root = tk.Tk()
tk_root.title("Countdown Timer")
tk_root.geometry("300x200")

label = tk.Label(tk_root, text="Enter time in seconds:")
label.pack()

entry = tk.Entry(tk_root)
entry.pack()

remaining_time = None
timer_running = False

def start_timer():
	global remaining_time, timer_running
	if not timer_running:
		try:
			remaining_time = int(entry.get())
			if remaining_time <= 0:
				result_label.config(text="Please enter a positive number.")
				return
			timer_running = True
			entry.config(state='disabled')
			result_label.config(text="")
			update_timer()
		except ValueError:
			result_label.config(text="Invalid input. Enter an integer.")

def update_timer():
	global remaining_time, timer_running
	if remaining_time > 0:
		time_label.config(text=f"Time left: {remaining_time} s")
		remaining_time -= 1
		tk_root.after(1000, update_timer)
	else:
		time_label.config(text="Time's up!")
		timer_running = False
		entry.config(state='normal')

def reset_timer():
	global remaining_time, timer_running
	timer_running = False
	time_label.config(text="")
	result_label.config(text="")
	entry.config(state='normal')

start_button = tk.Button(tk_root, text="Start", command=start_timer)
start_button.pack(pady=5)

reset_button = tk.Button(tk_root, text="Reset", command=reset_timer)
reset_button.pack(pady=5)

time_label = tk.Label(tk_root, text="")
time_label.pack(pady=10)

result_label = tk.Label(tk_root, text="", fg="red")
result_label.pack()

tk_root.mainloop()

