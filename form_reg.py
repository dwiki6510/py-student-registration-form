import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


def submit_form():
    # Retrieve values from the form
    first_name = entry_first_name.get().strip()
    last_name = entry_last_name.get().strip()
    gender = gender_var.get()
    birth_place = entry_birth_place.get().strip()
    birth_date = entry_birth_date.get().strip()
    citizenship = entry_citizenship.get().strip()
    major = major_var.get()
    religion = religion_var.get()
    email = entry_email.get().strip()
    contact_number = entry_contact_number.get().strip()
    

    # --- Validasi input tidak boleh kosong ---
    if not first_name or not last_name or not citizenship or not birth_place or not birth_date \
       or not email or not contact_number:
        messagebox.showerror("Error", "Please fill in all fields!")
        return

    # --- Validasi format tanggal lahir (DD/MM/YYYY) ---
    try:
        # cek apakah sesuai format
        datetime.strptime(birth_date, "%d/%m/%Y")
    except ValueError:
        messagebox.showerror("Error", "Birth Date must be in format DD/MM/YYYY!")
        return

    # Jika semua validasi lolos, tampilkan data
    result_label.config(
        text=f"Registration Form Successfully Created!\n"
             f"First Name: {first_name}\n"
             f"Last Name: {last_name}\n"
             f"Gender: {gender}"
             f"Birth Place: {birth_place}\n"
             f"Birth Date: {birth_date}\n"
             f"Citizenship: {citizenship}\n"
             f"Major: {major}\n"
             f"Religion: {religion}\n"
             f"Email: {email}\n"
             f"Contact Number: {contact_number}\n",
        foreground="blue"
    )

    # Reset form setelah submit
    entry_first_name.delete(0, tk.END)
    entry_last_name.delete(0, tk.END)
    gender_combobox.set("Male")
    entry_birth_place.delete(0, tk.END)
    entry_birth_date.delete(0, tk.END)
    entry_citizenship.delete(0, tk.END)
    major_combobox.set(" ")
    religion_combobox.set(" ")
    entry_email.delete(0, tk.END)
    entry_contact_number.delete(0, tk.END)
    


# Create main window
root = tk.Tk()
root.title("Form Registrasi Mahasiswa Baru")
root.geometry("720x770")
root.configure(bg="lightgreen")


# Create labels
label_first_name = ttk.Label(root, text="First Name:", foreground="purple")
label_last_name = ttk.Label(root, text="Last Name:", foreground="purple")
label_gender = ttk.Label(root, text="Gender:", foreground="purple")
label_birth_place = ttk.Label(root, text="Birth Place:", foreground="purple")
label_birth_date = ttk.Label(root, text="Birth Date (DD/MM/YYYY):", foreground="purple")
label_citizenship = ttk.Label(root, text="Citizenship:", foreground="purple")
label_major = ttk.Label(root, text="Major:", foreground="purple")
label_religion = ttk.Label(root, text="Religion:", foreground="purple")
label_email = ttk.Label(root, text="Email:", foreground="purple")
label_contact_number = ttk.Label(root, text="Contact Number:", foreground="purple")



# Create entry widgets
entry_first_name = ttk.Entry(root)
entry_last_name = ttk.Entry(root)
entry_birth_place = ttk.Entry(root)
entry_birth_date = ttk.Entry(root)
entry_citizenship = ttk.Entry(root)
entry_email = ttk.Entry(root)
entry_contact_number = ttk.Entry(root)

# Create a Combobox for gender
gender_var = tk.StringVar()
gender_combobox = ttk.Combobox(
    root,
    textvariable=gender_var,
    values=["Male", "Female"],
    state="readonly"
)
gender_combobox.set("Male")  # Default value

# Create a Combobox for major
major_var = tk.StringVar()
major_combobox = ttk.Combobox(
    root,
    textvariable=major_var,
    values=["Informatics Engineering", "Information Systems"],
    state="readonly"
)
major_combobox.set(" ") # Default value

# Create a Combobox for religion
religion_var = tk.StringVar()
religion_combobox = ttk.Combobox(
    root,
    textvariable=religion_var,
    values=["Muslim", "Christian", "Catholic", "Hindu", "Buddha", "Konghucu"],
    state="readonly"
)
religion_combobox.set(" ") # Default value

# Create submit button
submit_button = ttk.Button(root, text="Submit", command=submit_form, style="TButton")


# Create label for displaying the result
result_label = ttk.Label(root, text="", foreground="blue")


# Place widgets on the grid
label_first_name.grid(row=0, column=0, padx=10, pady=5, sticky="w")
label_last_name.grid(row=1, column=0, padx=10, pady=5, sticky="w")
label_gender.grid(row=2, column=0, padx=10, pady=5, sticky="w")
label_birth_place.grid(row=3, column=0, padx=10, pady=5, sticky="w")
label_birth_date.grid(row=4, column=0, padx=10, pady=5, sticky="w")
label_citizenship.grid(row=5, column=0, padx=10, pady=5, sticky="w")
label_major.grid(row=6, column=0, padx=10, pady=5, sticky="w")
label_religion.grid(row=7, column=0, padx=10, pady=5, sticky="w")
label_email.grid(row=8, column=0, padx=10, pady=5, sticky="w")
label_contact_number.grid(row=9, column=0, padx=10, pady=5, sticky="w")



entry_first_name.grid(row=0, column=1, padx=10, pady=5, sticky="w")
entry_last_name.grid(row=1, column=1, padx=10, pady=5, sticky="w")
gender_combobox.grid(row=2, column=1, padx=10, pady=5, sticky="w")
entry_birth_place.grid(row=3, column=1, padx=10, pady=5, sticky="w")
entry_birth_date.grid(row=4, column=1, padx=10, pady=5, sticky="w")
entry_citizenship.grid(row=5, column=1, padx=10, pady=5, sticky="w")
major_combobox.grid(row=6, column=1, padx=10, pady=5, sticky="w")
religion_combobox.grid(row=7, column=1, padx=10, pady=5, sticky="w")
entry_email.grid(row=8, column=1, padx=10, pady=5, sticky="w")
entry_contact_number.grid(row=9, column=1, padx=10, pady=5, sticky="w")


submit_button.grid(row=10, column=0, columnspan=2, pady=10)
result_label.grid(row=11, column=0, columnspan=2, pady=10)


# Configure style for the submit button
style = ttk.Style()
style.configure("TButton", foreground="red")


# Run the Tkinter main loop
root.mainloop()
