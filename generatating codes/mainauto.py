import tkinter as tk
import subprocess
import os
from tkinter import messagebox  # Import messagebox for confirmation dialogs

# Function to run the selected shapes
def run_selected_shapes():
    # Get the ranges from the input boxes
    try:
        m_start = int(entry_m_start.get())
        m_end = int(entry_m_end.get())
        n_start = int(entry_n_start.get())
        n_end = int(entry_n_end.get())
    except ValueError:
        output_text.set("Please enter valid integers for the ranges.")
        return

    base_output_folder = "CordinateData"
    base_img_output_folder = "ImgData"

    # Get the selection state of each shape
    domino_selected = domino_var.get() == 1
    tetramino_selected = tetramino_var.get() == 1
    tromino_selected = tromino_var.get() == 1

    # Create the base folder if it doesn't exist
    if not os.path.exists(base_output_folder):
        os.makedirs(base_output_folder)

    messages = []  # List to collect output messages

    # Check for combinations of selected shapes
    if domino_selected and tetramino_selected and tromino_selected:
        for m in range(m_start, m_end + 1):
            for n in range(n_start, n_end + 1):
                shape_output_folder = os.path.join(base_output_folder, "Tetramino+Domino+Tromino", f"grid_{m}_{n}")
                if os.path.exists(shape_output_folder):
                    messages.append(f"Skipped generating output for Tetramino+Domino+Tromino in {shape_output_folder}.")
                    continue
                os.makedirs(shape_output_folder, exist_ok=True)
                subprocess.run(["python", "domino+tromino+tetramino.py", str(m), str(n), shape_output_folder])
                messages.append(f"Generated output for Tetramino+Domino+Tromino in {shape_output_folder}.")
                img_output_folder = os.path.join(base_img_output_folder, "Tetramino+Domino+Tromino", f"grid_{m}_{n}")
                if not os.path.exists(img_output_folder):
                    os.makedirs(img_output_folder)
                subprocess.run(["python", "draw.py", shape_output_folder, img_output_folder])
    
    elif domino_selected and tetramino_selected:
        for m in range(m_start, m_end + 1):
            for n in range(n_start, n_end + 1):
                shape_output_folder = os.path.join(base_output_folder, "Tetramino+Domino", f"grid_{m}_{n}")
                if os.path.exists(shape_output_folder):
                    messages.append(f"Skipped generating output for Tetramino+Domino in {shape_output_folder}.")
                    continue
                os.makedirs(shape_output_folder, exist_ok=True)
                subprocess.run(["python", "tetramino+domino.py", str(m), str(n), shape_output_folder])
                messages.append(f"Generated output for Tetramino+Domino in {shape_output_folder}.")
                img_output_folder = os.path.join(base_img_output_folder, "Tetramino+Domino", f"grid_{m}_{n}")
                if not os.path.exists(img_output_folder):
                    os.makedirs(img_output_folder)
                subprocess.run(["python", "draw.py", shape_output_folder, img_output_folder])
    
    elif tetramino_selected and tromino_selected:
        for m in range(m_start, m_end + 1):
            for n in range(n_start, n_end + 1):
                shape_output_folder = os.path.join(base_output_folder, "Tetramino+Tromino", f"grid_{m}_{n}")
                if os.path.exists(shape_output_folder):
                    messages.append(f"Skipped generating output for Tetramino+Tromino in {shape_output_folder}.")
                    continue
                os.makedirs(shape_output_folder, exist_ok=True)
                subprocess.run(["python", "tromino+tetramino.py", str(m), str(n), shape_output_folder])
                messages.append(f"Generated output for Tetramino+Tromino in {shape_output_folder}.")
                img_output_folder = os.path.join(base_img_output_folder, "Tetramino+Tromino", f"grid_{m}_{n}")
                if not os.path.exists(img_output_folder):
                    os.makedirs(img_output_folder)
                subprocess.run(["python", "draw.py", shape_output_folder, img_output_folder])
    
    elif domino_selected and tromino_selected:
        # Domino and Tromino selected - Run tromino+domino.py
        for m in range(m_start, m_end + 1):
            for n in range(n_start, n_end + 1):
                shape_output_folder = os.path.join(base_output_folder, "Tromino+Domino", f"grid_{m}_{n}")
                if os.path.exists(shape_output_folder):
                    messages.append(f"Skipped generating output for Tromino+Domino in {shape_output_folder}.")
                    continue
                os.makedirs(shape_output_folder, exist_ok=True)
                subprocess.run(["python", "tromino+domino.py", str(m), str(n), shape_output_folder])
                messages.append(f"Generated output for Tromino+Domino in {shape_output_folder}.")
                img_output_folder = os.path.join(base_img_output_folder, "Tromino+Domino", f"grid_{m}_{n}")
                if not os.path.exists(img_output_folder):
                    os.makedirs(img_output_folder)
                subprocess.run(["python", "draw.py", shape_output_folder, img_output_folder])

    elif domino_selected:
        # Only Domino selected - Run domino.py
        for m in range(m_start, m_end + 1):
            for n in range(n_start, n_end + 1):
                shape_output_folder = os.path.join(base_output_folder, "Domino", f"grid_{m}_{n}")
                if os.path.exists(shape_output_folder):
                    messages.append(f"Skipped generating output for Domino in {shape_output_folder}.")
                    continue
                os.makedirs(shape_output_folder, exist_ok=True)
                subprocess.run(["python", "domino.py", str(m), str(n), shape_output_folder])
                messages.append(f"Generated output for Domino in {shape_output_folder}.")
                img_output_folder = os.path.join(base_img_output_folder, "Domino", f"grid_{m}_{n}")
                if not os.path.exists(img_output_folder):
                    os.makedirs(img_output_folder)
                subprocess.run(["python", "draw.py", shape_output_folder, img_output_folder])

    elif tetramino_selected:
        # Only Tetramino selected - Run tetramino.py
        for m in range(m_start, m_end + 1):
            for n in range(n_start, n_end + 1):
                shape_output_folder = os.path.join(base_output_folder, "Tetramino", f"grid_{m}_{n}")
                if os.path.exists(shape_output_folder):
                    messages.append(f"Skipped generating output for Tetramino in {shape_output_folder}.")
                    continue
                os.makedirs(shape_output_folder, exist_ok=True)
                subprocess.run(["python", "tetramino.py", str(m), str(n), shape_output_folder])
                messages.append(f"Generated output for Tetramino in {shape_output_folder}.")
                img_output_folder = os.path.join(base_img_output_folder, "Tetramino", f"grid_{m}_{n}")
                if not os.path.exists(img_output_folder):
                    os.makedirs(img_output_folder)
                subprocess.run(["python", "draw.py", shape_output_folder, img_output_folder])

    elif tromino_selected:
        # Only Tromino selected - Run tromino.py
        for m in range(m_start, m_end + 1):
            for n in range(n_start, n_end + 1):
                shape_output_folder = os.path.join(base_output_folder, "Tromino", f"grid_{m}_{n}")
                if os.path.exists(shape_output_folder):
                    messages.append(f"Skipped generating output for Tromino in {shape_output_folder}.")
                    continue
                os.makedirs(shape_output_folder, exist_ok=True)
                subprocess.run(["python", "tromino.py", str(m), str(n), shape_output_folder])
                messages.append(f"Generated output for Tromino in {shape_output_folder}.")
                img_output_folder = os.path.join(base_img_output_folder, "Tromino", f"grid_{m}_{n}")
                if not os.path.exists(img_output_folder):
                    os.makedirs(img_output_folder)
                subprocess.run(["python", "draw.py", shape_output_folder, img_output_folder])

    else:
        messages.append("Please select at least one shape.")

    # Run DeleteBlank.py at the end
    subprocess.run(["python", "DeleteBlank.py"])

    # Display all collected messages
    output_text.set("\n".join(messages))

# Create the main Tkinter window
root = tk.Tk()
root.title("Shape Selector")

# Define variables for checkboxes
domino_var = tk.IntVar()
tetramino_var = tk.IntVar()
tromino_var = tk.IntVar()

# Labels and entry fields for range of m
label_m_range = tk.Label(root, text="Enter range for m (start and end):")
label_m_range.grid(row=0, column=0, padx=10, pady=10)

label_m_start = tk.Label(root, text="Start:")
label_m_start.grid(row=1, column=0, padx=10, pady=10)
entry_m_start = tk.Entry(root)
entry_m_start.grid(row=1, column=1, padx=10, pady=10)

label_m_end = tk.Label(root, text="End:")
label_m_end.grid(row=1, column=2, padx=10, pady=10)
entry_m_end = tk.Entry(root)
entry_m_end.grid(row=1, column=3, padx=10, pady=10)

# Labels and entry fields for range of n
label_n_range = tk.Label(root, text="Enter range for n (start and end):")
label_n_range.grid(row=2, column=0, padx=10, pady=10)

label_n_start = tk.Label(root, text="Start:")
label_n_start.grid(row=3, column=0, padx=10, pady=10)
entry_n_start = tk.Entry(root)
entry_n_start.grid(row=3, column=1, padx=10, pady=10)

label_n_end = tk.Label(root, text="End:")
label_n_end.grid(row=3, column=2, padx=10, pady=10)
entry_n_end = tk.Entry(root)
entry_n_end.grid(row=3, column=3, padx=10, pady=10)

# Checkboxes for shape selection
checkbox_domino = tk.Checkbutton(root, text="Domino", variable=domino_var)
checkbox_domino.grid(row=4, column=0, padx=10, pady=10)

checkbox_tetramino = tk.Checkbutton(root, text="Tetramino", variable=tetramino_var)
checkbox_tetramino.grid(row=4, column=1, padx=10, pady=10)

checkbox_tromino = tk.Checkbutton(root, text="Tromino", variable=tromino_var)
checkbox_tromino.grid(row=4, column=2, padx=10, pady=10)

# Run button
run_button = tk.Button(root, text="Run", command=run_selected_shapes)
run_button.grid(row=5, column=1, padx=10, pady=20)

# Output text
output_text = tk.StringVar()
output_label = tk.Label(root, textvariable=output_text, justify="left")
output_label.grid(row=6, column=0, columnspan=4, padx=10, pady=10)

# Start the Tkinter main loop
root.mainloop()
