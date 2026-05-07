import csv
import os
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox

FILE_NAME = "expenses.csv"

# Ensure file exists
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Date", "Buyer", "Seller", "Item", "Qty", "Price", "Total"])

# Generate ID
def generate_id():
    return datetime.now().strftime("%Y%m%d%H%M%S")

# Add item to list
def add_item():
    try:
        item = entry_item.get()
        qty = int(entry_qty.get())
        price = float(entry_price.get())

        total = qty * price

        tree.insert("", "end", values=(item, qty, price, total))

        entry_item.delete(0, tk.END)
        entry_qty.delete(0, tk.END)
        entry_price.delete(0, tk.END)

    except:
        messagebox.showerror("Error", "Invalid input!")

# Save receipt
def save_receipt():
    receipt_id = generate_id()
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    buyer = entry_buyer.get()
    seller = entry_seller.get()

    if buyer == "" or seller == "":
        messagebox.showwarning("Warning", "Buyer and Seller required!")
        return

    items = []
    grand_total = 0

    for row in tree.get_children():
        item = tree.item(row)["values"]
        total = float(item[3])
        grand_total += total

        items.append([receipt_id, date, buyer, seller, item[0], item[1], item[2], total])

    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(items)

    messagebox.showinfo("Saved", f"Receipt saved!\nTotal: {grand_total}")

    tree.delete(*tree.get_children())

# View expenses
def view_expenses():
    window = tk.Toplevel(root)
    window.title("All Expenses")
    window.configure(bg="lightblue")

    text = tk.Text(window, width=80, height=20)
    text.pack()

    with open(FILE_NAME, mode='r') as file:
        for line in file:
            text.insert(tk.END, line)

# Summary
def view_summary():
    total = 0
    today = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Date"].startswith(today):
                total += float(row["Total"])

    messagebox.showinfo("Summary", f"Today's Total: {total}")

# GUI
root = tk.Tk()
logo = tk.PhotoImage(file="money.png")
# Apply the icon
root.iconphoto(False, logo)
root.title("e-Resibo")
root.geometry("1200x700")

root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)

# Background color
root.configure(bg="lightblue")

initialize_file()

# Buyer/Seller
tk.Label(root, text="Buyer", bg="lightblue", font=("Verdana", 17, "bold")).grid(row=0, column=0, pady=5)
entry_buyer = tk.Entry(root, width=20, font=("Arial", 16))
entry_buyer.grid(row=0, column=1)

tk.Label(root, text="Seller", bg="lightblue", font=("Verdana", 17, "bold")).grid(row=1, column=0, pady=5)
entry_seller = tk.Entry(root, width=20, font=("Arial", 16))
entry_seller.grid(row=1, column=1)

# Item inputs
tk.Label(root, text="Item", bg="lightblue", font=("Verdana", 17, "bold")).grid(row=2, column=0, pady=5)
entry_item = tk.Entry(root, width=20, font=("Arial", 16))
entry_item.grid(row=2, column=1)

tk.Label(root, text="Quantity", bg="lightblue", font=("Verdana", 17, "bold")).grid(row=3, column=0, pady=5)
entry_qty = tk.Entry(root, width=20, font=("Arial", 16))
entry_qty.grid(row=3, column=1)

tk.Label(root, text="Price", bg="lightblue", font=("Verdana", 17, "bold")).grid(row=4, column=0, pady=5)
entry_price = tk.Entry(root, width=20, font=("Arial", 16))
entry_price.grid(row=4, column=1)

# Buttons
tk.Button(root, text="Add Item", bg="white", command=add_item, font=("Arial", 10, "bold")).grid(row=5, column=0, columnspan=2, pady=10)

# table style
style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", font=("Segoe UI", 12), rowheight=30)
style.configure("Treeview.Heading", font=("Segoe UI", 12, "bold"))

# Table
tree = ttk.Treeview(root, columns=("Item", "Qty", "Price", "Total"), show="headings", height=8)
tree.heading("Item", text="Item")
tree.heading("Qty", text="Qty")
tree.heading("Price", text="Price")
tree.heading("Total", text="Total")

tree.column("Item", width=200, stretch=True)
tree.column("Qty", width=100, stretch=True)
tree.column("Price", width=100, stretch=True)
tree.column("Total", width=100, stretch=True)

tree.grid(row=6, column=0, columnspan=2, padx=10, pady=10, sticky="ew")

# Bottom buttons
tk.Button(root, text="Save Receipt", bg="lightgray", font=("Arial", 10, "bold"), command=save_receipt).grid(row=7, column=0, pady=5)
tk.Button(root, text="View Expenses", bg="lightgray", font=("Arial", 10, "bold"), command=view_expenses).grid(row=7, column=1, pady=5)

tk.Button(root, text="View Summary", bg="lightgray", font=("Arial", 10, "bold"), command=view_summary).grid(row=8, column=0, columnspan=2, pady=10)

root.mainloop()