import tkinter
import math
import tkinter.messagebox
import random

root = tkinter.Tk()
root.minsize(350, 260)
root.title('Guess the Product')

number1 = random.randint(1,10)
number2=random.randint(1,10)
product= number1 * number2

def check_num():
    text_guess.get()
    guess = int(guess)
    if guess > product:
        tkinter.messagebox.showinfo("high", "Your guess is too high")
    if guess < product:
        tkinter.messagebox.showinfo("low", "Your guess is too low.")
    if guess == product:
        tkinter.messagebox.showinfo("Good", "You're right!")

label = tkinter.Label(root, text = "Guess the product game")
label.pack()

label_guess = tkinter.Label(root, text = "Take a guess:")
label_guess.place(x= 10, y=90)
text_guess = tkinter.Entry(root, width=10)
text_guess.place(x=90, y=90)
btnCheck = tkinter.Button(root, text = "Guess", command=check_num)
btnCheck.place(x= 200, y=90, width= 45, height = 28)

tkinter.messagebox.showinfo("Intro", "Well, I am thinking of a product of two numbers from 1-10. One of them is " +str(number1))

root.mainloop()