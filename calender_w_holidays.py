from tkinter import *
from tkinter import ttk
import calendar

# Window
root = Tk()
root.title("Lunar Holiday Calendar")
root.geometry("800x650")
root.config(bg="#101820")

# Holidays
holidays = {
    "01 Jan": "🎉 New Year",
    "26 Jan": "🇮🇳 Republic Day",
    "15 Aug": "🇮🇳 Independence Day",
    "02 Oct": "🕊 Gandhi Jayanti",
    "25 Dec": "🎄 Christmas"
}

# Function
def show_calendar():
    year = int(year_box.get())

    cal = calendar.month(year, selected_month.current() + 1)

    output.delete(1.0, END)

    output.insert(END, "🌙 Lunar Holiday Calendar 🌙\n\n")
    output.insert(END, cal)

    output.insert(END, "\n🎊 Holidays 🎊\n\n")

    for date, holiday in holidays.items():
        output.insert(END, f"{date} {year} ➜ {holiday}\n")

# Title
title = Label(
    root,
    text="✨ Lunar Holiday Calendar ✨",
    font=("Consolas", 26, "bold"),
    bg="#101820",
    fg="#f2aa4c"
)
title.pack(pady=20)

# Frame
frame = Frame(root, bg="#101820")
frame.pack()

# Year Entry
year_label = Label(
    frame,
    text="Year:",
    font=("Arial", 14),
    bg="#101820",
    fg="white"
)
year_label.grid(row=0, column=0, padx=10)

year_box = Entry(
    frame,
    font=("Arial", 14),
    width=10,
    justify="center"
)
year_box.grid(row=0, column=1, padx=10)

# Month Dropdown
month_label = Label(
    frame,
    text="Month:",
    font=("Arial", 14),
    bg="#101820",
    fg="white"
)
month_label.grid(row=0, column=2, padx=10)

months = list(calendar.month_name)[1:]

selected_month = ttk.Combobox(
    frame,
    values=months,
    font=("Arial", 12),
    state="readonly",
    width=15
)
selected_month.grid(row=0, column=3, padx=10)
selected_month.current(0)

# Button
show_btn = Button(
    root,
    text="Show Calendar 📅",
    font=("Arial", 13, "bold"),
    bg="#f2aa4c",
    fg="black",
    padx=15,
    pady=5,
    command=show_calendar
)
show_btn.pack(pady=20)

# Output Box
output = Text(
    root,
    width=75,
    height=25,
    font=("Consolas", 11),
    bg="#17252a",
    fg="#def2f1",
    bd=0
)
output.pack(pady=10)

root.mainloop()