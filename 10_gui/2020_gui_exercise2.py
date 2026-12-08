""" Opgave "GUI step 2":

Som altid skal du læse hele opgavebeskrivelsen omhyggeligt, før du begynder at løse opgaven.

Kopier denne fil til din egen løsningsmappe. Skriv din løsning ind i kopien.

--------

Bruge det, du har lært i GUI-eksempelfilerne, og byg den GUI, der er afbildet i images/gui_2020.png

Genbrug din kode fra "GUI step 1".

GUI-strukturen bør være som følger:
    main window
        labelframe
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

padx = 20
pady = 5

main_window = tk.Tk()
main_window.title('A very useful app')
main_window.geometry("200x200")

def empty_entry():
    entry_1.delete(0, tk.END)

main_frame = tk.LabelFrame(main_window, text="Container")
main_frame.grid(padx=padx, pady=pady)

frame_1 = tk.Frame(main_frame)
frame_1.grid(padx=padx, pady=pady)
label_1 = tk.Label(frame_1, text="ID")
label_1.grid(padx=padx, pady=pady)
entry_1 = tk.Entry(frame_1, width=6)
entry_1.grid(padx=padx, pady=pady)

frame_2 = tk.Frame(main_frame)
frame_2.grid(padx=padx, pady=pady)
button_1 = tk.Button(frame_2, text="Create")
button_1.grid(padx=padx, pady=pady)
button_2 = tk.Button(frame_2, text="Clear Entry", command=empty_entry)
button_2.grid(padx=padx, pady=pady)

if __name__ == "__main__":
    main_window.mainloop()
