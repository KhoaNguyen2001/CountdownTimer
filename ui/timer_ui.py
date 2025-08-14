import tkinter as tk

class CountdownTimerUI:
    def __init__(self, master, start_callback, reset_callback):
        self.master = master
        self.label = tk.Label(master, text="Enter time in seconds:")
        self.label.pack()

        self.entry = tk.Entry(master)
        self.entry.pack()

        self.start_button = tk.Button(master, text="Start", command=start_callback)
        self.start_button.pack(pady=5)

        self.reset_button = tk.Button(master, text="Reset", command=reset_callback)
        self.reset_button.pack(pady=5)

        self.time_label = tk.Label(master, text="")
        self.time_label.pack(pady=10)

        self.result_label = tk.Label(master, text="", fg="red")
        self.result_label.pack()

    def get_time(self):
        return self.entry.get()

    def set_time_label(self, text):
        self.time_label.config(text=text)

    def set_result_label(self, text):
        self.result_label.config(text=text)

    def disable_entry(self):
        self.entry.config(state='disabled')

    def enable_entry(self):
        self.entry.config(state='normal')

    def reset(self):
        self.set_time_label("")
        self.set_result_label("")
        self.enable_entry()
