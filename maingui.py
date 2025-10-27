from tkinter import *
from tkinter import ttk , messagebox
import os

from basicsql import *

# PATH = os.getcwd()
# print(PATH)
# p1 = os.path.join(PATH , "tab1.png")

GUI = Tk()

w = 1000
h = 600 

ws = GUI.winfo_screenwidth()
hs = GUI.winfo_screenheight()

x = (ws/2)-(w/2)
y = (hs/2)-(h/2)



GUI.geometry(f"{w}x{h}+{x:.0f}+{y:.0f}")

# GUI.geometry("700x600")
GUI.title("Program Loong Shop")

######################### MENU #########################################
menubar = Menu(GUI)
GUI.config(menu = menubar)

# File Menu
filemenu = Menu(menubar , tearoff=0)
menubar.add_cascade(label="File" , menu=filemenu)
filemenu.add_command(label="Open Menu" , command= lambda: print("Open Menu"))
filemenu.add_command(label="Exit Program" , command= lambda: GUI.quit())


# About Menu

def AboutMenu(event=None):
    GUI2 = Toplevel()
    w = 500
    h = 300 
    
    ws = GUI.winfo_screenwidth()
    hs = GUI.winfo_screenheight()
    
    x = (ws/2)-(w/2)
    y = (hs/2)-(h/2)
    
    
    
    GUI2.geometry(f"{w}x{h}+{x:.0f}+{y:.0f}")
    
    uncle_icon = PhotoImage(file="uncle.png").subsample(2) # subsample(2) use for resize (size/2)
    Label(GUI2 , image=uncle_icon).pack()
    
    Label(GUI2 , text="This is Program for sell product \n Tel.: 0812345678" , font= FONT1).pack()
    
    
    GUI2.mainloop()


aboutmenu = Menu(menubar , tearoff=0)
menubar.add_cascade(label="About" , menu=aboutmenu)
aboutmenu.add_command(label="Detail Program" , command=AboutMenu)

GUI.bind("<F12>" , AboutMenu)

######################### TAB #########################################
Tab = ttk.Notebook(GUI)
Tab.pack(fill=BOTH , expand=1)

T1 = Frame(Tab)
T2 = Frame(Tab)




tab_icon1 = PhotoImage(file="tab1.png")
tab_icon2 = PhotoImage(file="tab2.png")


Tab.add(
    T1 , 
    text= "Menu" , 
    image= tab_icon1 , 
    compound= TOP
)
Tab.add(
    T2 , 
    text= "Add Product" , 
    image= tab_icon2 , 
    compound= TOP
)

FONT1 = (None , 20)
FONT2 = (None , 18)
######################### TAB1 ######################################
L1 = Label(
    T1 , 
    text= "Menu" , 
    font= FONT1
)
L1.pack()

# Zone 1
F1 = Frame(T1)
F1.place(x=20 , y=50 )

def apple():
    v_title.set("Apple")
    v_price.set("200")
    v_quantity.set("1")

def product(t,p):
    v_title.set(t)
    v_price.set(p)
    v_quantity.set(1)

cart = {}

def button_insert(b,t,p,q=1):
    table_sales.delete(*table_sales.get_children())
    
    if b not in cart:
        cart[b] = [b,t,p,q]
    else:
        cart[b][3] = cart[b][3] + 1 #เพิ่มครั้งละ 1 ถ้าหากมีข้อมูลอยู่แล้ว
    
    for c in cart.values():
        table_sales.insert('','end',values=c)

database = [
    ["Apple" , 100],
    ["Banana" , 20],
    ["Mango" , 30],
    ["Coconut" , 40],
    ["Durian" , 200],
    ['Pineapple', 50],
    ['Grapes', 60],
    ['Peach', 70],
    ['Orange', 80],
    ['Strawberry', 90],
    ['Watermelon', 110],
    ['Papaya', 120],
    ['Lychee', 130],
    ['Avocado', 140],
    ['Blueberry', 150],
    ['Kiwi', 160],
    ['Plum', 170],
    ['Cherry', 180],
    ['Pear', 190],
    ['Apricot', 210]
]

datadict = [
    {"title": "Apple", "price": 100},
    {"title": "Banana", "price": 20},
    {"title": "Mango", "price": 30},
    {"title": "Coconut", "price": 40},
    {"title": "Durian", "price": 200},
    {"title": "Pineapple", "price": 50},
    {"title": "Grapes", "price": 60},
    {"title": "Peach", "price": 70},
    {"title": "Orange", "price": 80},
    {"title": "Strawberry", "price": 90},
    {"title": "Watermelon", "price": 110},
    {"title": "Papaya", "price": 120},
    {"title": "Lychee", "price": 130},
    {"title": "Avocado", "price": 140},
    {"title": "Blueberry", "price": 150},
    {"title": "Kiwi", "price": 160},
    {"title": "Plum", "price": 170},
    {"title": "Cherry", "price": 180},
    {"title": "Pear", "price": 190},
    {"title": "Apricot", "price": 210}
]

col = 0
row = 0

# for i,db in enumerate(database[:15] , start=1):
#     B = ttk.Button(F1 , text= db[0] , command= lambda pd=db: button_insert('-',pd[0],pd[1],1))
#     B.grid(row= row , column= col , ipadx= 10 , ipady= 20 , padx= 5)
#     col = col + 1
#     if i % 3 == 0:
#         col = 0
#         row = row + 1

for i,db in enumerate(view_product(allfield=False) , start=1):
    B = ttk.Button(F1 , text= db[1] , command= lambda pd=db: button_insert(pd[0],pd[1],pd[2],1))
    B.grid(row= row , column= col , ipadx= 10 , ipady= 20 , padx= 5)
    col = col + 1
    if i % 3 == 0:
        col = 0
        row = row + 1

# for i,db in enumerate(datadict , start=1):
#     B = ttk.Button(F1 , text= db["title"] , command= lambda pd=db: product(pd["title"] , pd["price"]))
#     B.grid(row= row , column= col , ipadx= 10 , ipady= 20 , padx= 5)
#     col = col + 1
#     if i % 3 == 0:
#         col = 0
#         row = row + 1




# B1 = ttk.Button(
#     F1 , 
#     text= "Apple" , 
#     command= lambda: product("Apple" , 20 , 1)
# )
# B1.grid(row= 1 , column= 0 , ipadx= 10 , ipady= 20)

# B2 = ttk.Button(
#     F1 , 
#     text= "Mango" ,
#     command= lambda: product("Mango" , 20 , 1)
# )
# B2.grid(row= 1 , column= 1 , ipadx= 10 , ipady= 20)

# B3 = ttk.Button(
#     F1 , 
#     text= "Orange" ,
#     command= lambda: product("Orange" , 20 , 1)
# )
# B3.grid(row= 1 , column= 2 , ipadx= 10 , ipady= 20)

GUI.bind("<F1>" , lambda x=None: v_quantity.set(float(v_quantity.get())+1)) # Spin Up
GUI.bind("<F2>" , lambda x=None: v_quantity.set(float(v_quantity.get())-1)) # Spin Down


# Zone 2

style = ttk.Style()
style.configure('Treeview.Heading' , font=(None , 12))

F2 = Frame(T1)
F2.place(x= 350 , y= 50)

v_search = StringVar()
search = ttk.Entry(
    F2 , 
    textvariable= v_search , 
    font= (None , 25) , 
    width= 12
)
search.pack(pady= 20)

def search_product(event=None):
    barcode = v_search.get()
    data = search_barcode(barcode)
    table_sales.delete(*table_sales.get_children())
    
    if data[0] not in cart:
        cart[data[0]] = [data[0],data[1],data[2],1]
    else:
        cart[data[0]][3] = cart[data[0]][3] + 1 #เพิ่มครั้งละ 1 ถ้าหากมีข้อมูลอยู่แล้ว
    
    for c in cart.values():
        table_sales.insert('','end',values=c)
        
    v_search.set("")
    search.focus()

search.bind('<Return>' , search_product)

sales_header = ['barcode','title','price','quantity']
sales_width = [150,200,70,70]

table_sales = ttk.Treeview(
    F2 , 
    columns= sales_header , 
    show= 'headings' , 
    height= 10
)
table_sales.pack()

for hd,w in zip(sales_header,sales_width):
    table_sales.heading(hd , text= hd)
    table_sales.column(hd , width= w , anchor='center')
    
table_sales.column('title' , anchor='w')
table_sales.column('price' , anchor='e')
table_sales.column('quantity' , anchor='e')



# def Calculate():
#     try:
#         title = v_title.get()
#         price = float(v_price.get())
#         quantity = float(v_quantity.get())
        
#         print(title , price , quantity)
        
#         Cal = price * quantity
#         text = f"Product: {title} \n Price: {price:,.2f} Bath \n Quantity: {quantity:,.2f} kg. \n Total: {Cal:,.2f} Bath"
#         v_result.set(text)
#         v_title.set("")
#         v_price.set("")
#         v_quantity.set("")
#     except Exception as e:
#         v_result.set("กรุณากรอกข้อมูลให้\nครบถ้วนและถูกต้อง")

###################### TAB2 #######################################################
def update_table_product():
    table_product.delete(*table_product.get_children()) #clear data in table
    data = view_product(allfield=False)
    for d in data:
        table_product.insert('' , 'end' , values=d)



FT21 = Frame(T2)
FT21.place(x=600 , y=50)

L2 = Label(
    FT21 , 
    text= "Add Product" , 
    font= FONT1
)
L2.pack(pady= 20)


v_barcode2 = StringVar()
v_title2 = StringVar()
v_price2 = StringVar()
v_category2 = StringVar()
v_category2.set("fruit")

L = Label(
    FT21 , 
    text= "Barcode", 
    font= FONT2
).pack()
ET21 = ttk.Entry(
    FT21 , 
    textvariable= v_barcode2 , 
    font= FONT2
)
ET21.pack()

L = Label(
    FT21 , 
    text= "Product name", 
    font= FONT2
).pack()
ET22 = ttk.Entry(
    FT21 , 
    textvariable= v_title2 , 
    font= FONT2
)
ET22.pack()

L = Label(
    FT21 , 
    text= "Price", 
    font= FONT2
).pack()
ET23 = ttk.Entry(
    FT21 , 
    textvariable= v_price2 , 
    font= FONT2
)
ET23.pack()

L = Label(
    FT21 , 
    text= "Type", 
    font= FONT2
).pack()
ET24 = ttk.Entry(
    FT21 , 
    textvariable= v_category2 , 
    font= FONT2
)
ET24.pack()


def savedata():
    try:
        barcode = v_barcode2.get()
        title = v_title2.get()
        price = v_price2.get()
        category = v_category2.get()
        insert_product(barcode , title , price , category)
        v_barcode2.set("")
        v_title2.set("")
        v_price2.set("")
        v_category2.set("fruit")
        update_table_product()
        ET21.focus()
    except Exception as e:
        messagebox.showerror("Error" , "กรุณากรอกรายละเอียดให้ครบถ้วนและถูกต้อง")



Bsave = ttk.Button(
    FT21 , 
    text="Save" , 
    command= savedata
)
Bsave.pack(ipadx= 20 , ipady= 10 , pady= 20)



################ ตารางโชว์ข้อมูลสินค้า #############################################

FT22 = Frame(T2)
FT22.place(x=20 , y=50)

product_header = ['barcode','title','price','category']
product_width = [150,200,50,100]

table_product = ttk.Treeview(
    FT22 , 
    columns= product_header , 
    show= 'headings' , 
    height= 10
)
table_product.pack()

for hd,w in zip(product_header,product_width):
    table_product.heading(hd , text= hd)
    table_product.column(hd , width= w , anchor='center')
    
table_product.column('price' , anchor='e')


# insert
# table_product.insert('','end',values=['1001','banana',20,'fruit'])



update_table_product()
GUI.mainloop()