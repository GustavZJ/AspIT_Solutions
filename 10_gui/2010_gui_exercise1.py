"""
Opgave "GUI step 1":

Som altid skal du læse hele opgavebeskrivelsen omhyggeligt, før du begynder at løse opgaven.

Kopier denne fil til din egen løsningsmappe. Skriv din løsning ind i kopien.

--------

Bruge det, du har lært i GUI-eksempelfilerne, og byg den GUI, der er afbildet i images/gui_2010.png

--------

Når dit program er færdigt, skal du skubbe det til dit github-repository.
"""
import tkinter as tk

padx = 20
pady = 5

main_window = tk.Tk()
main_window.title('A very useful app')
main_window.geometry("200x200")

frame_1 = tk.LabelFrame(main_window, text="Container")
frame_1.grid(padx=padx, pady=pady)
label_1 = tk.Label(frame_1, text="ID")
label_1.grid(padx=padx, pady=pady)
entry_1 = tk.Entry(frame_1, width=6)
entry_1.grid(padx=padx, pady=pady)
button_1 = tk.Button(frame_1, text="Create")
button_1.grid(padx=padx, pady=pady)


if __name__ == "__main__":
    main_window.mainloop()