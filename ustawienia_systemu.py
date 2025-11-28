import tkinter as tk
from tkinter import ttk



def show_theme_selection(event=None):
    selected = theme_combo.get()
    theme_label.config(text=f"Wybrany motyw: {selected}")

def start_save_process():
    status_bar.start(10)
    save_button.config(state="disabled")
    root.after(3000, stop_save_process)

def stop_save_process():
    status_bar.stop()
    save_button.config(state="normal")
    print("Ustawienia zapisane!")  # komunikat w konsoli

# --- Glowne okno ---

root = tk.Tk()
root.title("Ustawienia Systemu")
root.geometry("400x300")

# --- Notebook (karty) ---

notebook = ttk.Notebook(root)
notebook.pack(pady=10, padx=10, expand=True, fill="both")

tab_appearance = ttk.Frame(notebook, padding=10)
tab_privacy = ttk.Frame(notebook, padding=10)

notebook.add(tab_appearance, text="Wygląd")
notebook.add(tab_privacy, text="Prywatność")

# --- Karta Wyglad ---

ttk.Label(tab_appearance, text="Wybierz motyw:").grid(row=0, column=0, padx=5, pady=5, sticky="w")

themes = ["Jasny", "Ciemny", "Systemowy"]
theme_combo = ttk.Combobox(tab_appearance, values=themes, state="readonly")
theme_combo.current(0)
theme_combo.grid(row=0, column=1, padx=5, pady=5, sticky="ew")


theme_label = ttk.Label(tab_appearance, text=f"Wybrany motyw: {themes[0]}")
theme_label.grid(row=1, column=0, columnspan=2, padx=5, pady=5, sticky="w")


high_contrast_var = tk.BooleanVar(value=False)
high_contrast_check = ttk.Checkbutton(
    tab_appearance,
    text="Włącz Wysoki Kontrast",
    variable=high_contrast_var
)
high_contrast_check.grid(row=2, column=0, columnspan=2, padx=5, pady=5, sticky="w")


theme_combo.bind("<<ComboboxSelected>>", show_theme_selection)


tab_appearance.columnconfigure(0, weight=1)
tab_appearance.columnconfigure(1, weight=1)

# --- Karta Prywatnosc ---

ttk.Label(tab_privacy, text="Poziom udostępniania danych:").grid(
    row=0, column=0, padx=5, pady=5, sticky="w"
)

privacy_var = tk.StringVar(value="Wszystkie")

privacy_all = ttk.Radiobutton(
    tab_privacy,
    text="Wszystkie",
    value="Wszystkie",
    variable=privacy_var
)
privacy_all.grid(row=1, column=0, padx=5, pady=2, sticky="w")

privacy_anon = ttk.Radiobutton(
    tab_privacy,
    text="Anonimowe",
    value="Anonimowe",
    variable=privacy_var
)
privacy_anon.grid(row=2, column=0, padx=5, pady=2, sticky="w")

privacy_none = ttk.Radiobutton(
    tab_privacy,
    text="Żadne",
    value="Żadne",
    variable=privacy_var
)
privacy_none.grid(row=3, column=0, padx=5, pady=2, sticky="w")

tab_privacy.columnconfigure(0, weight=1)



bottom_frame = ttk.Frame(root, padding=10)
bottom_frame.pack(side="bottom", fill="x")

status_bar = ttk.Progressbar(
    bottom_frame,
    orient="horizontal",
    length=300,
    mode="indeterminate"
)
status_bar.pack(side="top", fill="x", pady=(0, 5))

save_button = ttk.Button(
    bottom_frame,
    text="Zapisz Ustawienia",
    command=start_save_process
)
save_button.pack(side="top")

root.mainloop()
