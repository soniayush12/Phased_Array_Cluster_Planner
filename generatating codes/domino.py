import copy
import sys
import os

horizontal, vertical = 1, -1

# Reading command line arguments
if len(sys.argv) != 4:
    print("Usage: python script.py <m> <n> <output_folder>")
    sys.exit()

m = int(sys.argv[1])
n = int(sys.argv[2])
output_folder = sys.argv[3]

# Convert relative path to absolute path
output_folder = os.path.abspath(output_folder)

# Check if m * n is even, otherwise exit
if m * n % 2 != 0:
    print(0)
    sys.exit()

# Create output folder if it doesn't exist
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

matrix = [[2 for _ in range(n)] for _ in range(m)]
i = count = 0
done = []

def mat_print(mat):
    for i in mat:
        print(i)
    print("")

def check_over(mat):
    for j in range(0, m):
        for k in range(0, n):
            if mat[j][k] == 2:
                return 0
    if mat in done:
        return 0
    done.append(mat)
    return 1

def generate(mat, i=0, dir=0):
    global count

    if check_over(mat):
        count += 1
        return

    r, c = i // n, i % n

    while i < m * n and mat[r][c] != 2:
        i += 1
        r, c = i // n, i % n

    if i >= m * n:
        return

    if i == 0 and dir == 0:  # Start
        new_mat = copy.deepcopy(mat)
        generate(new_mat, i, horizontal)
        generate(new_mat, i, vertical)
        return

    if dir == horizontal:
        if c + 1 == n:
            return
        if mat[r][c + 1] != 2:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = 1
        new_mat[r][c + 1] = 0
        generate(new_mat, i, horizontal)
        generate(new_mat, i, vertical)

    elif dir == vertical:
        if r + 1 == m:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = -1
        new_mat[r + 1][c] = 0
        generate(new_mat, i, horizontal)
        generate(new_mat, i, vertical)

def give_coords(mat):
    out = []
    for r in range(m):
        for c in range(n):
            if mat[r][c] == 0:
                continue
            try:
                if mat[r][c] == 1 and mat[r][c + 1] == 0:
                    out.append([[r, c], [r, c + 1]])
                elif mat[r][c] == -1 and mat[r + 1][c] == 0:
                    out.append([[r, c], [r + 1, c]])
            except IndexError:
                continue
    return out

def print_give_coords(coords, index):
    filename = os.path.join(output_folder, f"set_{index + 1}.txt")

    with open(filename, 'w') as f:
        f.write(f"{m} {n} \n\n")  # Write dimensions at the beginning
        for i in coords:
            f.write(f"{i[0][0]}, {i[0][1]}, {i[1][0]}, {i[1][1]}\n")

generate(matrix)
for index, mat in enumerate(done):
    coords = give_coords(mat)
    print_give_coords(coords, index)
