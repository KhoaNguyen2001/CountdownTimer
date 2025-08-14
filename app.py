import tkinter as tk
from ui.timer_ui import CountdownTimerUI

remaining_time = None
timer_running = False

def start_timer(ui, root):
	global remaining_time, timer_running
	if not timer_running:
		try:
			remaining_time = int(ui.get_time())
			if remaining_time <= 0:
				ui.set_result_label("Please enter a positive number.")
				return
			timer_running = True
			ui.disable_entry()
			ui.set_result_label("")
			update_timer(ui, root)
		except ValueError:
			ui.set_result_label("Invalid input. Enter an integer.")

def update_timer(ui, root):
	global remaining_time, timer_running
	if remaining_time > 0:
		ui.set_time_label(f"Time left: {remaining_time} s")
		remaining_time -= 1
		root.after(1000, lambda: update_timer(ui, root))
	else:
		ui.set_time_label("Time's up!")
		timer_running = False
		ui.enable_entry()


def reset_timer(ui):
	global timer_running, remaining_time
	timer_running = False
	remaining_time = None
	ui.reset()



def main():
	tk_root = tk.Tk()
	tk_root.title("Countdown Timer")
	tk_root.geometry("300x200")
	ui = CountdownTimerUI(
		tk_root,
		lambda: start_timer(ui, tk_root),
		lambda: reset_timer(ui)
	)
	tk_root.mainloop()

if __name__ == "__main__":
	main()