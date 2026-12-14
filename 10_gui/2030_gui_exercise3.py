"""Opgave "GUI step 3":

Som altid skal du læse hele opgavebeskrivelsen omhyggeligt, før du begynder at løse opgaven.

Kopier denne fil til din egen løsningsmappe. Skriv din løsning ind i kopien.

--------

Bruge det, du har lært i GUI-eksempelfilerne, og byg den GUI, der er afbildet i images/gui_2030.png

Genbrug din kode fra "GUI step 2".

GUI-strukturen bør være som følger:
    main window
        labelframe
            frame
                treeview and scrollbar
            frame
                labels and entries
            frame
                buttons

Funktionalitet:
    Klik på knappen "clear entry boxes" sletter teksten i alle indtastningsfelter (entries).

--------

Når dit program er færdigt, skal du skubbe det til dit github-repository.
"""
import tkinter as tk
from tkinter import ttk

def clear_entries():
    for widget in frame_2.winfo_children():
        if isinstance(widget, tk.Entry):
            widget.delete(0, tk.END)

padx = 8
pady = 4
rowheight = 24

main_window = tk.Tk()
main_window.title('My first tree view')
main_window.geometry("900x500")


label_frame = tk.LabelFrame(main_window, text="Some things")
label_frame.grid(padx=padx, pady=pady)

frame_1 = tk.Frame(label_frame)
frame_1.grid(padx=padx, pady=pady)
tree_1_scrollbar = tk.Scrollbar(frame_1)
tree_1_scrollbar.grid(row=5, column=6, sticky="ns")
tree_1 = ttk.Treeview(frame_1)
tree_1.grid(row=5, column=5, padx=0, pady=pady)
tree_1_scrollbar.config(command=tree_1.yview)
tree_1["columns"] = ("name", "type", "value")
tree_1.column("#0", width=0, stretch=tk.NO)  # Suppress the annoying first empty column.
tree_1.column("name", anchor=tk.E, width=180)
tree_1.column("type", anchor=tk.W, width=130)
tree_1.column("value", anchor=tk.W, width=60)

tree_1.heading("#0", text="", anchor=tk.W) # Create treeview column headings
tree_1.heading("name", text="Name", anchor=tk.CENTER)
tree_1.heading("type", text="Type", anchor=tk.CENTER)
tree_1.heading("value", text="Value", anchor=tk.CENTER)

frame_2 = tk.Frame(label_frame)
frame_2.grid(row=0, column=1, padx=padx, pady=pady)
label_1 = tk.Label(frame_2, text="Enter something")
label_1.grid(padx=padx, pady=pady)
entry_1 = tk.Entry(frame_2)
entry_1.grid(row=1, padx=padx, pady=pady)
label_2 = tk.Label(frame_2, text="Enter something else")
label_2.grid(row=2, padx=padx, pady=pady)
entry_2 = tk.Entry(frame_2)
entry_2.grid(row=3, padx=padx, pady=pady)

frame_3 = tk.Frame(label_frame)
frame_3.grid(row=1, column=1, padx=padx, pady=pady)
button_1 = tk.Button(frame_3, text="Clear entries", command=clear_entries)
button_1.grid(padx=padx, pady=pady)

if __name__ == '__main__':
    main_window.mainloop()
