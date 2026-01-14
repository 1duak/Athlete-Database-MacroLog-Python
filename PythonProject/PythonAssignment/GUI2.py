from tkinter import *

def displayDialog(window, data_list, title):
    popup = Toplevel(window)
    popup.geometry("800x400")
    popup.title(title)

    text = Text(popup, undo=True, width=100, height=25)
    text.place(x=20, y=50)

    def closePopup():
        popup.destroy()

    Button(popup, text="Close", command=closePopup).place(x=10, y=10)

    for row in data_list:
        line = ""
        for item in row:
            line += str(item) + "\t"
        line += "\n"
        text.insert(END, line)
