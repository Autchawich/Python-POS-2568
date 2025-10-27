from tkinter import *
from tkinter import ttk , messagebox

GUI = Tk()
GUI.geometry("800x500")
GUI.title("Fruit Shop")
#GUI.config(background="white")

FONT1 = (None , 20)

L1 = Label(
    GUI , 
    text="Program Fruit Shop" , 
    font= FONT1
)
L1.pack()

# Zone 1
F1 = Frame(GUI)
F1.place(x=20 , y=50 )

def apple():
    v_title.set("Apple")
    v_price.set("200")
    v_quantity.set("1")

def product(t,p,q):
    v_title.set(t)
    v_price.set(p)
    v_quantity.set(q)

B1 = ttk.Button(
    F1 , 
    text= "Apple" , 
    command= lambda: product("Apple" , 20 , 1)
)
B1.grid(row= 1 , column= 0 , ipadx= 10 , ipady= 20)

B2 = ttk.Button(
    F1 , 
    text= "Mango" ,
    command= lambda: product("Mango" , 20 , 1)
)
B2.grid(row= 1 , column= 1 , ipadx= 10 , ipady= 20)

B3 = ttk.Button(
    F1 , 
    text= "Orange" ,
    command= lambda: product("Orange" , 20 , 1)
)
B3.grid(row= 1 , column= 2 , ipadx= 10 , ipady= 20)

GUI.bind("<F1>" , lambda x=None: v_quantity.set(float(v_quantity.get())+1)) # Spin Up
GUI.bind("<F2>" , lambda x=None: v_quantity.set(float(v_quantity.get())-1)) # Spin Down


# Zone 2
F2 = Frame(GUI)
F2.place(x= 450 , y= 50)

L = Label(
    F2 , 
    text= "Product" , 
    font= FONT1
)
L.pack()

v_title = StringVar()
E1 = ttk.Entry(
    F2 , 
    textvariable= v_title , 
    font= FONT1
)
E1.pack()
E1.focus()

L = Label(
    F2 , 
    text= "Price" , 
    font= FONT1
)
L.pack()

v_price = StringVar()
E2 = ttk.Entry(
    F2 , 
    textvariable= v_price , 
    font= FONT1
)
E2.pack()

L = Label(
    F2 , 
    text= "Quantity" , 
    font= FONT1
)
L.pack()

v_quantity = StringVar()
E3 = ttk.Entry(
    F2 , 
    textvariable= v_quantity , 
    font= FONT1
)
E3.pack()

# Zone 3

def Calculate():
    try:
        title = v_title.get()
        price = float(v_price.get())
        quantity = float(v_quantity.get())
        
        print(title , price , quantity)
        
        Cal = price * quantity
        text = f"Product: {title} \n Price: {price:,.2f} Bath \n Quantity: {quantity:,.2f} kg. \n Total: {Cal:,.2f} Bath"
        v_result.set(text)
        v_title.set("")
        v_price.set("")
        v_quantity.set("")
    except Exception as e:
        v_result.set("กรุณากรอกข้อมูลให้ครบถ้วนและถูกต้อง")


BC1 = ttk.Button(
    F2 , 
    text= "Calculate" , 
    command= Calculate
)
BC1.pack(pady= 20 , ipady= 20 , ipadx= 10)

v_result = StringVar()
v_result.set("------- result -------")
R1 = Label(
    GUI , 
    textvariable= v_result , 
    font= FONT1
)
R1.place(x= 100 , y= 330)


GUI.mainloop()