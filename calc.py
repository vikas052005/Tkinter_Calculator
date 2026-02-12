import tkinter as tk

def press(value):
    entry.insert(tk.END,value)  
    '''Called when a number or operator button is called Inserts the pressed value at the end of Entry Widget..'''

def clear():
    entry.delete(0, tk.END)
    '''Clears the calculator screen
    Deletes all characters from index 0 to End '''

#Back space button
def backspace():
    current = entry.get()
    if current:
        entry.delete(len(current)-1,tk.END)

def cal():
    try:
        result = eval(entry.get())
        '''entry.get() retrives the expression (e.g --5+3)
        eval() evaluates the string as a python expression'''
        entry.delete(0 , tk.END)  

        entry.insert(0,result)    
    except:
        entry.delete(0,tk.END)
        entry.insert(0,"Invalid Expression")
        '''Handles invalid expressions (eg--> 6+=)
        Display appropriate message instead of crashing'''
root = tk.Tk()
root.title("Mini Calculator")
root.configure(bg="#060606") 
root.resizable(False,False)  


entry =tk.Entry(
    root,
    font =("Times new roman",20),
    bg= "#161515",
    fg='white',
    bd=0,
    justify='right'
)
'''Text input field
Acts as calculator display
Right-aligned for better calculator look'''

entry.grid(row=0,column=0,columnspan=4,padx=12,pady=12,ipady=10)



buttons=[
    "7","8","9","/",                              
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]


r=1
c=0    
for b in buttons:
    cmd = cal if b=="=" else lambda x=b:press(x)
    '''if button is "=" it call cal()
    else it call press() with the button value lambda x=b prevents late binding issue'''
    tk.Button(
        root,
        text=b,
        command=cmd, 
        font=('Times new Roman',15),
        width=5,
        height=3,
        bg="#5fc4c4" if b in "+-*/" else "#3a3a3a",
        fg='white',
        bd=0
    ).grid(row=r,column=c,padx=6,pady=6)
    c+=1
    if c==4:
        r+=1
        c=0

tk.Button(
    root,
    text="Clear",
    command=clear,
    font=("Calibri",14),
    bg='#ff3b3b',
    fg="white",
    bd=0,
    width=18,
    height=2
).grid(row=r,column=0,columnspan=2,pady=8)

tk.Button(
    root,
    text='Back',
    command=backspace,
    font=('Calibri',14),
    bg="#415c41",
    fg='white',
    bd=0,
    width=18,
    height=2
).grid(row=r,column=2,columnspan=2,pady=8)

root.mainloop()
'''Keeps the window running
 Listen  for user interactions'''
