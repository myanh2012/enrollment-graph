#Myanh Nguyen
#lab2.py - GUI for Enrollment

import tkinter as tk
from tkinter import messagebox
from enrollment import Enrollment
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class MainWin:
    def __init__(self, master):
        self.master = master
        self.master.title("California Community College Enrollment")

        try:
            self.enroll = Enrollment()
        except SystemExit:
            messagebox.showerror("File Error",
                                 "One or more required files could not be opened. Please check 'age.txt' and 'enrollment.csv'.")
            master.destroy()
            return

        self.setup_widgets()

    def setup_widgets(self):
        """setting up all the buttons and text on main window"""
        # Title
        title_label = tk.Label(self.master, text="California Community Colleges Enrollment")
        title_label.pack()

        # Buttons
        button_frame = tk.Frame(self.master)
        button_frame.pack()

        total_button = tk.Button(button_frame, text="Total Enrollment Trend", command=self.total_enrollment_popup)
        total_button.pack(side=tk.LEFT)

        group_button = tk.Button(button_frame, text="Enrollment by age", command=self.all_age_group_popup)
        group_button.pack(side=tk.LEFT)

        year_button = tk.Button(button_frame, text="Enrollment by year", command=self.open_year_menu)
        year_button.pack(side=tk.LEFT)


        # Min/Max display
        stat_frame = tk.Frame(self.master)
        stat_frame.pack(fill=tk.X)

        max_enroll = self.enroll.get_max_enrollment()
        min_enroll = self.enroll.get_min_enrollment()

        tk.Label(stat_frame, text=f"Max total enrollment: {max_enroll:,}").pack(side=tk.LEFT)
        tk.Label(stat_frame, text=f"Min total enrollment: {min_enroll:,}").pack(side=tk.RIGHT)

    def open_year_menu(self):
        win = tk.Toplevel(self.master)
        win.title("Select a Year")
        L = tk.Label(win, text="Choose a year to view age group enrollments:")
        L.pack()

        self.year_var = tk.StringVar()
        self.year_var.set(self.enroll.years[0])  # default selection

        for year in self.enroll.years:
            tk.Radiobutton(win, text=year, variable=self.year_var, value=year).pack(anchor=tk.W)

        confirm_button = tk.Button(win, text="Show Chart", command=lambda: self.plot_by_year_window(win))
        confirm_button.pack()

    def plot_by_year_window(self, window):
        year = self.year_var.get()
        if not year:
            messagebox.showerror("Input Error", "Please select a year.")
        else:
            window.destroy()
            self.DisplayWin(lambda: self.enroll.ageGroup_in_given_year(year))

    def total_enrollment_popup(self):
        self.DisplayWin(self.enroll.total_enrollment_trend)

    def all_age_group_popup(self):
        self.DisplayWin(self.enroll.all_age_group_trend)

    def DisplayWin(self, plot_func):
        topWin = tk.Toplevel(self.master)
        topWin.title("Enrollment Chart")
        topWin.grab_set()  # work on 1 window and disabling the rest
        topWin.focus_set()  # grey out other windows
        topWin.transient()  # only show top window on task bar

        fig = plt.figure(figsize=(8, 6))
        plot_func()
        C = FigureCanvasTkAgg(fig, master=topWin)
        C.draw()
        C.get_tk_widget().pack()


class main():
    master = tk.Tk()
    app = MainWin(master)
    master.mainloop()


main()

