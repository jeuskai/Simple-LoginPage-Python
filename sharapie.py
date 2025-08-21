import tkinter

window = tkinter.Tk()
window.title("Welcome")
window.geometry('500x500')
window.configure(bg='#FFC5A6')

label = tkinter.Label(
    window,
    text="HAPPY BIRTHDAY  \n SHARAPIE!!",
    font=("Comic Sans MS", 30, "bold"),
    bg='#FFC5A6',
    fg='#FF0080'
)
label.pack(pady=20)
canvas = tkinter.Canvas(window, width=500, height=400, bg='#FFC5A6', highlightthickness=0)
canvas.pack()


window.mainloop()
