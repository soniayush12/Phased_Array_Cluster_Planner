import copy
import sys
import os

shapes = [k for k in range(8)]

# Get m, n, and output folder from command-line arguments
if len(sys.argv) < 4:
    print("Usage: python script.py <m> <n> <output_folder>")
    sys.exit(1)

m = int(sys.argv[1])
n = int(sys.argv[2])
output_folder = sys.argv[3]

matrix = [[-1 for _ in range(n)] for _ in range(m)]
i = count = 0

done = []


def mat_print(mat):
    for i in mat:
        print(*i)
    print("")


def check_over(mat):
    for j in range(0, m):
        for k in range(0, n):
            if mat[j][k] == -1:
                return 0
    if mat in done:
        return 0
    done.append(mat)
    return 1


def generate(mat, i=0, shape=-1):
    global count

    if check_over(mat):
        count += 1
        return

    r, c = i//n, i % n

    while i < m*n and mat[r][c] != -1:
        i += 1
        r, c = i//n, i % n

    if i >= m*n:
        return

    if i == 0 and shape == -1:  # start
        new_mat = copy.deepcopy(mat)
        for s in range(8):
            generate(new_mat, i, shapes[s])
        return

    if shape == shapes[0]:
        if c == 0 or r == m-1:
            return
        if mat[r+1][c] != -1 or mat[r+1][c-1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+1][c-1] = 8
        for s in range(8):
            generate(new_mat, i, shapes[s])

    elif shape == shapes[1]:
        if c == n-1 or r == m-1:
            return
        if mat[r+1][c] != -1 or mat[r+1][c+1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+1][c+1] = 8
        for s in range(8):
            generate(new_mat, i, shapes[s])

    elif shape == shapes[2]:
        if c == n-1 or r == m-1:
            return
        if mat[r][c+1] != -1 or mat[r+1][c+1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r][c+1] = new_mat[r+1][c+1] = 8
        for s in range(8):
            generate(new_mat, i, shapes[s])

    elif shape == shapes[3]:
        if c == n-1 or r == m-1:
            return
        if mat[r][c+1] != -1 or mat[r+1][c] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r][c+1] = new_mat[r+1][c] = 8
        for s in range(8):
            generate(new_mat, i, shapes[s])

    elif shape == shapes[4]:
        if c == n-1 or c == n-2:
            return
        if mat[r][c+1] != -1 or mat[r][c+2] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r][c+1] = new_mat[r][c+2] = 8
        for s in range(8):
            generate(new_mat, i, shapes[s])

    elif shape == shapes[5]:
        if r == m-1 or r == m-2:
            return
        if mat[r+1][c] != -1 or mat[r+2][c] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+2][c] = 8
        for s in range(8):
            generate(new_mat, i, shapes[s])

    elif shape == shapes[6]:
        if c == n-1:
            return
        if mat[r][c+1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r][c+1] = 8
        for s in range(8):
            generate(new_mat, i, shapes[s])

    elif shape == shapes[7]:
        if r == m-1:
            return
        if mat[r+1][c] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = 8
        for s in range(8):
            generate(new_mat, i, shapes[s])


def give_coords(mat):
    # return format -=> [  [[x01,y01],[x02,y02],[x03,y03]]  ,  [[x11,y11],[x12,y12],[x13,y13]]  ,..]
    out = []
    for r in range(m):
        for c in range(n):
            if mat[r][c] == 8:
                continue
            try:
                if mat[r][c] == shapes[0]:
                    out.append([[r, c], [r+1, c], [r+1, c-1]])
                elif mat[r][c] == shapes[1]:
                    out.append([[r, c], [r+1, c], [r+1, c+1]])
                elif mat[r][c] == shapes[2]:
                    out.append([[r, c], [r, c+1], [r+1, c+1]])
                elif mat[r][c] == shapes[3]:
                    out.append([[r, c], [r+1, c], [r, c+1]])
                elif mat[r][c] == shapes[4]:
                    out.append([[r, c], [r, c+1], [r, c+2]])
                elif mat[r][c] == shapes[5]:
                    out.append([[r, c], [r+1, c], [r+2, c]])
                elif mat[r][c] == shapes[6]:
                    out.append([[r, c], [r, c+1]])
                elif mat[r][c] == shapes[7]:
                    out.append([[r, c], [r+1, c]])
            except IndexError:
                continue
    return out


def print_give_coords(coords, index):
    filename = os.path.join(output_folder, f"set_{index+1}.txt")

    with open(filename, 'w') as f:
        f.write(f"{m} {n} \n\n")  # Write dimensions at the beginning
        for i in coords:
            try:
                f.write(f"{i[0][0]}, {i[0][1]},{i[1][0]}, {i[1][1]},{i[2][0]}, {i[2][1]}\n")
            except:
                f.write(f"{i[0][0]}, {i[0][1]},{i[1][0]}, {i[1][1]}\n")


generate(matrix)
for index, mat in enumerate(done):
    print_give_coords(give_coords(mat), index)  # for generating textfiles
    # mat_print(mat) # for printing each matrix

print(count)
