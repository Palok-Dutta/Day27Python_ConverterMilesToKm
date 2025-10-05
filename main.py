from tkinter import *

window = Tk()
window.title("My first GUI program")
window.minsize(100,100)

input = Entry()
input.grid(column=1, row=0)


my_label = Label(text="Miles", font=("Arial", 20, "bold"))
my_label.grid(column=2, row=0)

my_label2 = Label(text="is equal to ", font=("Arial", 20, "bold"))
my_label2.grid(column=0, row=1)

def button_clicked():
    print("You clicked button")
    entered_text = input.get()
    entered_int = int(entered_text)
    entered_int *= 1.6
    text.insert(END, f"{entered_int}")
button = Button(text="Convert", command=button_clicked)
button.grid(column=1, row=2)

text = Text(height=1, width=15)
text.grid(column=1, row=1)

my_label3 = Label(text="Km", font=("Arial", 20, "bold"))
my_label3.grid(column=2, row=1)

window.mainloop()