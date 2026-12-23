import tkinter as tk
from tkinter import messagebox
root = tk.Tk()
root.title("resturant management system")
root.geometry("500x500")
menu = {
    "burger": 10,
    "pizza": 99,
    "fries": 1,
    "sandwich": 1000,
    "drinks": 20
}
quantities = {}
tk.Label(root,text="resturant management system", font=("Arial",18,"bold")).pack(pady=15)
for item,price in menu.items():
    frame = tk.Frame(root)
    frame.pack(pady=5)
    tk.Label(frame,text=f"{item} - ${price}",
             width=20,anchor="w").pack(side="left")
    entry = tk.Entry(frame,width=5)
    entry.pack(side="left")
    quantities[item] = entry
def place_order():
    total = 0
    summary = "Order summary:\n \n"
    for item,entry in quantities.items():
        if entry.get().isdigit():
            quantity = int(entry.get())
            cost = quantity * menu[item]
            total += cost
            if quantity >0:
                summary += f"{item}:{quantity} x ${menu[item]} = $ {cost}\n"
    if total >0:
        summary += f"\n Total Cost: ${total}"
        messagebox.showinfo("Order placed",summary)
    else:
        messagebox.showerror("Error", "please order at least one item.")
tk.Button(root,text="place order",
          command=place_order,
          font=("Arial",12, "bold")).pack(pady=20)
root.mainloop()