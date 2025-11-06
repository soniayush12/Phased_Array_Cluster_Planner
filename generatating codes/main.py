import tkinter as tk
from tkinter import messagebox
import subprocess
import os

# Function to run the selected shapes
def run_selected_shapes():
    m = entry_m.get()
    n = entry_n.get()
    
    # Validate inputs for m and n
    if not (m.isdigit() and n.isdigit()):
        messagebox.showerror("Input Error", "Please enter valid integers for m and n.")
        return
    
    m = int(m)
    n = int(n)

    base_output_folder = "CordinateData"
    base_img_output_folder = "ImgData"
    
    # Get the selection state of each shape
    domino_selected = domino_var.get() == 1
    tetramino_selected = tetramino_var.get() == 1
    tromino_selected = tromino_var.get() == 1
    
    # Ensure at least one shape is selected
    if not (domino_selected or tetramino_selected or tromino_selected):
        messagebox.showerror("Selection Error", "Please select at least one shape.")
        return

    # Create the base folder if it doesn't exist
    if not os.path.exists(base_output_folder):
        os.makedirs(base_output_folder)
    
    # Check for combinations of selected shapes
    if domino_selected and tetramino_selected and tromino_selected:
        # Domino and Tromino selected - Run tromino+domino.py
        shape_output_folder = os.path.join(base_output_folder, "Tetramino+Domino+Tromino", f"grid_{m}_{n}")
        if os.path.exists(shape_output_folder):
            response = messagebox.askyesno(
                title="Folder Exists",
                message=f"The folder '{shape_output_folder}' already exists. Do you want to skip this generation?"
            )
            if response:  # User chose to skip
                messagebox.showinfo("Skipped", f"Skipped generating output for Tetramino+Domino+Tromino in {shape_output_folder}.")
                return
        
        os.makedirs(shape_output_folder, exist_ok=True)
        subprocess.run(["python", "domino+tromino+tetramino.py", str(m), str(n), shape_output_folder])
        messagebox.showinfo("Success", f"Generated output for domino+tromino+tetramino in {shape_output_folder}.")
        
        # Run draw.py for Tromino+Domino
        img_output_folder = os.path.join(base_img_output_folder, "Tetramino+Domino+Tromino", f"grid_{m}_{n}")
        if not os.path.exists(img_output_folder):
            os.makedirs(img_output_folder)
        subprocess.run(["python", "draw.py", shape_output_folder, img_output_folder])
        messagebox.showinfo("Images Drawn", f"Images were drawn for Tetramino+Domino+Tromino and saved in {img_output_folder}.")
    
    elif domino_selected and tetramino_selected:
        # Domino and Tromino selected - Run tromino+domino.py
        shape_output_folder = os.path.join(base_output_folder, "Tetramino+Domino", f"grid_{m}_{n}")
        if os.path.exists(shape_output_folder):
            response = messagebox.askyesno(
                title="Folder Exists",
                message=f"The folder '{shape_output_folder}' already exists. Do you want to skip this generation?"
            )
            if response:  # User chose to skip
                messagebox.showinfo("Skipped", f"Skipped generating output for Tetramino+Domino in {shape_output_folder}.")
                return
        
        os.makedirs(shape_output_folder, exist_ok=True)
        subprocess.run(["python", "tetramino+domino.py", str(m), str(n), shape_output_folder])
        messagebox.showinfo("Success", f"Generated output for Tetramino+Domino in {shape_output_folder}.")
        
        # Run draw.py for Tromino+Domino
        img_output_folder = os.path.join(base_img_output_folder, "Tetramino+Domino", f"grid_{m}_{n}")
        if not os.path.exists(img_output_folder):
            os.makedirs(img_output_folder)
        subprocess.run(["python", "draw.py", shape_output_folder, img_output_folder])
        messagebox.showinfo("Images Drawn", f"Images were drawn for Tetramino+Domino and saved in {img_output_folder}.")
    
    elif tetramino_selected and tromino_selected:
       # Domino and Tromino selected - Run tromino+domino.py
        shape_output_folder = os.path.join(base_output_folder, "Tetramino+Tromino", f"grid_{m}_{n}")
        if os.path.exists(shape_output_folder):
            response = messagebox.askyesno(
                title="Folder Exists",
                message=f"The folder '{shape_output_folder}' already exists. Do you want to skip this generation?"
            )
            if response:  # User chose to skip
                messagebox.showinfo("Skipped", f"Skipped generating output for Tetramino+Tromino in {shape_output_folder}.")
                return
        
        os.makedirs(shape_output_folder, exist_ok=True)
        subprocess.run(["python", "tromino+tetramino.py", str(m), str(n), shape_output_folder])
        messagebox.showinfo("Success", f"Generated output for Tromino+Domino in {shape_output_folder}.")
        
        # Run draw.py for Tromino+Domino
        img_output_folder = os.path.join(base_img_output_folder, "Tetramino+Tromino", f"grid_{m}_{n}")
        if not os.path.exists(img_output_folder):
            os.makedirs(img_output_folder)
        subprocess.run(["python", "draw.py", shape_output_folder, img_output_folder])
        messagebox.showinfo("Images Drawn", f"Images were drawn for Tetramino+Tromino and saved in {img_output_folder}.")
    
    elif domino_selected and tromino_selected:
        # Domino and Tromino selected - Run tromino+domino.py
        shape_output_folder = os.path.join(base_output_folder, "Tromino+Domino", f"grid_{m}_{n}")
        if os.path.exists(shape_output_folder):
            response = messagebox.askyesno(
                title="Folder Exists",
                message=f"The folder '{shape_output_folder}' already exists. Do you want to skip this generation?"
            )
            if response:  # User chose to skip
                messagebox.showinfo("Skipped", f"Skipped generating output for Tromino+Domino in {shape_output_folder}.")
                return
        
        os.makedirs(shape_output_folder, exist_ok=True)
        subprocess.run(["python", "tromino+domino.py", str(m), str(n), shape_output_folder])
        messagebox.showinfo("Success", f"Generated output for Tromino+Domino in {shape_output_folder}.")
        
        # Run draw.py for Tromino+Domino
        img_output_folder = os.path.join(base_img_output_folder, "Tromino+Domino", f"grid_{m}_{n}")
        if not os.path.exists(img_output_folder):
            os.makedirs(img_output_folder)
        subprocess.run(["python", "draw.py", shape_output_folder, img_output_folder])
        messagebox.showinfo("Images Drawn", f"Images were drawn for Tromino+Domino and saved in {img_output_folder}.")

    elif domino_selected:
        # Only Domino selected - Run domino.py
        shape_output_folder = os.path.join(base_output_folder, "Domino", f"grid_{m}_{n}")
        if os.path.exists(shape_output_folder):
            response = messagebox.askyesno(
                title="Folder Exists",
                message=f"The folder '{shape_output_folder}' already exists. Do you want to skip this generation?"
            )
            if response:
                messagebox.showinfo("Skipped", f"Skipped generating output for Domino in {shape_output_folder}.")
                return

        os.makedirs(shape_output_folder, exist_ok=True)
        subprocess.run(["python", "domino.py", str(m), str(n), shape_output_folder])
        messagebox.showinfo("Success", f"Generated output for Domino in {shape_output_folder}.")

        # Run draw.py for Domino
        img_output_folder = os.path.join(base_img_output_folder, "Domino", f"grid_{m}_{n}")
        if not os.path.exists(img_output_folder):
            os.makedirs(img_output_folder)
        subprocess.run(["python", "draw.py", shape_output_folder, img_output_folder])
        messagebox.showinfo("Images Drawn", f"Images were drawn for Domino and saved in {img_output_folder}.")

    elif tetramino_selected:
        # Only Tetramino selected - Run tetramino.py
        shape_output_folder = os.path.join(base_output_folder, "Tetramino", f"grid_{m}_{n}")
        if os.path.exists(shape_output_folder):
            response = messagebox.askyesno(
                title="Folder Exists",
                message=f"The folder '{shape_output_folder}' already exists. Do you want to skip this generation?"
            )
            if response:
                messagebox.showinfo("Skipped", f"Skipped generating output for Tetramino in {shape_output_folder}.")
                return

        os.makedirs(shape_output_folder, exist_ok=True)
        subprocess.run(["python", "tetramino.py", str(m), str(n), shape_output_folder])
        messagebox.showinfo("Success", f"Generated output for Tetramino in {shape_output_folder}.")

        # Run draw.py for Tetramino
        img_output_folder = os.path.join(base_img_output_folder, "Tetramino", f"grid_{m}_{n}")
        if not os.path.exists(img_output_folder):
            os.makedirs(img_output_folder)
        subprocess.run(["python", "draw.py", shape_output_folder, img_output_folder])
        messagebox.showinfo("Images Drawn", f"Images were drawn for Tetramino and saved in {img_output_folder}.")

    elif tromino_selected:
        # Only Tromino selected - Run tromino.py
        shape_output_folder = os.path.join(base_output_folder, "Tromino", f"grid_{m}_{n}")
        if os.path.exists(shape_output_folder):
            response = messagebox.askyesno(
                title="Folder Exists",
                message=f"The folder '{shape_output_folder}' already exists. Do you want to skip this generation?"
            )
            if response:
                messagebox.showinfo("Skipped", f"Skipped generating output for Tromino in {shape_output_folder}.")
                return

        os.makedirs(shape_output_folder, exist_ok=True)
        subprocess.run(["python", "tromino.py", str(m), str(n), shape_output_folder])
        messagebox.showinfo("Success", f"Generated output for Tromino in {shape_output_folder}.")

        # Run draw.py for Tromino
        img_output_folder = os.path.join(base_img_output_folder, "Tromino", f"grid_{m}_{n}")
        if not os.path.exists(img_output_folder):
            os.makedirs(img_output_folder)
        subprocess.run(["python", "draw.py", shape_output_folder, img_output_folder])
        messagebox.showinfo("Images Drawn", f"Images were drawn for Tromino and saved in {img_output_folder}.")

# Create the main Tkinter window
root = tk.Tk()
root.title("Shape Selector")

# Define variables for checkboxes
domino_var = tk.IntVar()
tetramino_var = tk.IntVar()
tromino_var = tk.IntVar()

# Labels and entry fields for grid size m and n
label_m = tk.Label(root, text="Enter value for m:")
label_m.grid(row=0, column=0, padx=10, pady=10)
entry_m = tk.Entry(root)
entry_m.grid(row=0, column=1, padx=10, pady=10)

label_n = tk.Label(root, text="Enter value for n:")
label_n.grid(row=1, column=0, padx=10, pady=10)
entry_n = tk.Entry(root)
entry_n.grid(row=1, column=1, padx=10, pady=10)

# Checkboxes for shape selection
checkbox_domino = tk.Checkbutton(root, text="Domino", variable=domino_var)
checkbox_domino.grid(row=2, column=0, padx=10, pady=10)

checkbox_tromino = tk.Checkbutton(root, text="Tromino", variable=tromino_var)
checkbox_tromino.grid(row=2, column=1, padx=10, pady=10)

checkbox_tetramino = tk.Checkbutton(root, text="Tetramino", variable=tetramino_var)
checkbox_tetramino.grid(row=2, column=2, padx=10, pady=10)

# Run button
run_button = tk.Button(root, text="Run", command=run_selected_shapes)
run_button.grid(row=3, column=1, padx=10, pady=20)

# Start the Tkinter main loop
root.mainloop()
