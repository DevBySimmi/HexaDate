from tkinter import *
import calendar

# Function
def show_calendar():
    year = int(year_field.get())

    cal = calendar.calendar(year)

    text_area.delete(1.0, END)
    text_area.insert(INSERT, cal)

# Window
root = Tk()
root.title("Luna Calendar")
root.geometry("600x500")
root.config(bg="#1e1e2f")

# Heading
heading = Label(
    root,
    text="📅 Calendar",
    font=("Arial", 24, "bold"),
    bg="#1e1e2f",
    fg="white"
)
heading.pack(pady=20)

# Year Input
year_label = Label(
    root,
    text="Enter Year:",
    font=("Arial", 14),
    bg="#1e1e2f",
    fg="white"
)
year_label.pack()

year_field = Entry(
    root,
    font=("Arial", 14),
    justify="center"
)
year_field.pack(pady=10)

# Button
show_btn = Button(
    root,
    text="Show Calendar 📆",
    font=("Arial", 12, "bold"),
    bg="#6c63ff",
    fg="white",
    command=show_calendar
)
show_btn.pack(pady=10)

# Text Area
text_area = Text(
    root,
    width=70,
    height=20,
    font=("Consolas", 10),
    bg="white",
    fg="#333"
)
text_area.pack(pady=20)

root.mainloop()
