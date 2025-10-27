from tkinter import *
from tkinter import ttk , messagebox


GUI = Tk()
GUI.geometry("500x400")
GUI.title("Program Lan some Loong")

def apple():
    text = "Apple import from NewZealand"
    messagebox.showinfo("Data Product" , text)

def mango():
    text = "Mango import from NaHEE"
    messagebox.showinfo("Data Product" , text)

def durian():
    text = "Durian from Thailand"
    messagebox.showinfo("Data Product" , text)

def grape():
    text = "Grape import from Japan"
    messagebox.showinfo("Data Product" , text)

L1 = Label(
    GUI , 
    text="Program Lan some loong",
    font=("tahoma" , 20)
)
L1.pack()

B1 = ttk.Button(
    GUI , 
    text= "Apple" , 
    command= apple
)
B1.pack(ipadx=20 , ipady=20)

B2 = ttk.Button(
    GUI , 
    text= "Mango" , 
    command= mango
)
B2.pack(ipadx=20 , ipady=20)

B3 = ttk.Button(
    GUI , 
    text= "Durian" , 
    command= durian
)
B3.pack(ipadx=20 , ipady=20)

B4 = ttk.Button(
    GUI , 
    text= "Grape" , 
    command= grape
)
B4.pack(ipadx=20 , ipady=20)


GUI.mainloop()