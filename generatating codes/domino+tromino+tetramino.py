import copy
import sys
import os

howMany = 2
Entropies = deque(maxlen=howMany)

# Read matrix size and output path from command-line arguments
if len(sys.argv) < 4:
    print("Usage: python script.py <m> <n> <output_folder>")
    sys.exit(1)

m = int(sys.argv[1])
n = int(sys.argv[2])
output_folder = sys.argv[3]

# Ensure the output folder exists
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

shapes = [k for k in range(27)]


if m*n % 4 != 0 or m == 0 or n == 0:
    print(0)
    sys.exit()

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
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    if shape == shapes[0]:
        if c == n-1 or c == n-2 or c == n-3:
            return
        if mat[r][c+1] != -1 or mat[r][c+2] != -1 or mat[r][c+3] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r][c+1] = new_mat[r][c+2] = new_mat[r][c+3] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[1]:
        if r == m-1 or r == m-2 or r == m-3:
            return
        if mat[r+1][c] != -1 or mat[r+2][c] != -1 or mat[r+3][c] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+2][c] = new_mat[r+3][c] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[2]:
        if r == m-1 or c == 0 or c == 1:
            return
        if mat[r+1][c] != -1 or mat[r+1][c-1] != -1 or mat[r+1][c-2] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+1][c-1] = new_mat[r+1][c-2] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[3]:
        if r == m-1 or c == n-1 or c == n-2:
            return
        if mat[r+1][c] != -1 or mat[r+1][c+1] != -1 or mat[r+1][c+2] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+1][c+1] = new_mat[r+1][c+2] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[4]:
        if r == m-1 or c == n-1 or c == n-2:
            return
        if mat[r+1][c+2] != -1 or mat[r][c+1] != -1 or mat[r][c+2] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c+2] = new_mat[r][c+1] = new_mat[r][c+2] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])

    elif shape == shapes[5]:
        if r == m-1 or c == n-1 or c == n-2:
            return
        if mat[r+1][c] != -1 or mat[r][c+1] != -1 or mat[r][c+2] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r][c+1] = new_mat[r][c+2] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[6]:
        if r == m-1 or r == m-2 or c == 0:
            return
        if mat[r+1][c] != -1 or mat[r+2][c] != -1 or mat[r+2][c-1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+2][c] = new_mat[r+2][c-1] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[7]:
        if r == m-1 or r == m-2 or c == n-1:
            return
        if mat[r+1][c] != -1 or mat[r+2][c] != -1 or mat[r+2][c+1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+2][c] = new_mat[r+2][c+1] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[8]:
        if r == m-1 or r == m-2 or c == n-1:
            return
        if mat[r][c+1] != -1 or mat[r+1][c+1] != -1 or mat[r+2][c+1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r][c+1] = new_mat[r+1][c+1] = new_mat[r+2][c+1] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[9]:
        if r == m-1 or r == m-2 or c == n-1:
            return
        if mat[r][c+1] != -1 or mat[r+1][c] != -1 or mat[r+2][c] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r][c+1] = new_mat[r+1][c] = new_mat[r+2][c] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[10]:
        if r == m-1 or r == m-2 or c == 0:
            return
        if mat[r+1][c] != -1 or mat[r+1][c-1] != -1 or mat[r+2][c-1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+1][c-1] = new_mat[r+2][c-1] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[11]:
        if r == m-1 or r == m-2 or c == n-1:
            return
        if mat[r+1][c] != -1 or mat[r+1][c+1] != -1 or mat[r+2][c+1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+1][c+1] = new_mat[r+2][c+1] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[12]:
        if r == m-1 or c == n-1 or c == n-2:
            return
        if mat[r][c+1] != -1 or mat[r+1][c+1] != -1 or mat[r+1][c+2] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r][c+1] = new_mat[r+1][c+1] = new_mat[r+1][c+2] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[13]:
        if r == m-1 or c == 0 or c == n-1:
            return
        if mat[r][c+1] != -1 or mat[r+1][c] != -1 or mat[r+1][c-1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r][c+1] = new_mat[r+1][c] = new_mat[r+1][c-1] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[14]:
        if r == m-1 or c == 0 or c == n-1:
            return
        if mat[r+1][c] != -1 or mat[r+1][c+1] != -1 or mat[r+1][c-1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+1][c+1] = new_mat[r+1][c-1] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[15]:
        if r == m-1 or c == n-1 or c == n-2:
            return
        if mat[r][c+1] != -1 or mat[r+1][c+1] != -1 or mat[r][c+2] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r][c+1] = new_mat[r+1][c+1] = new_mat[r][c+2] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[16]:
        if r == m-1 or r == m-2 or c == 0:
            return
        if mat[r+1][c] != -1 or mat[r+1][c-1] != -1 or mat[r+2][c] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+1][c-1] = new_mat[r+2][c] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[17]:
        if r == m-1 or r == m-2 or c == n-1:
            return
        if mat[r+1][c] != -1 or mat[r+1][c+1] != -1 or mat[r+2][c] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+1][c+1] = new_mat[r+2][c] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
        return

    elif shape == shapes[18]:
        if r == m-1 or c == n-1:
            return
        if mat[r+1][c] != -1 or mat[r+1][c+1] != -1 or mat[r][c+1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+1][c+1] = new_mat[r][c+1] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])

    elif shape == shapes[19]:
        if c == 0 or r == m-1:
            return
        if mat[r+1][c] != -1 or mat[r+1][c-1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+1][c-1] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])

    elif shape == shapes[20]:
        if c == n-1 or r == m-1:
            return
        if mat[r+1][c] != -1 or mat[r+1][c+1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+1][c+1] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])

    elif shape == shapes[21]:
        if c == n-1 or r == m-1:
            return
        if mat[r][c+1] != -1 or mat[r+1][c+1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r][c+1] = new_mat[r+1][c+1] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])

    elif shape == shapes[22]:
        if c == n-1 or r == m-1:
            return
        if mat[r][c+1] != -1 or mat[r+1][c] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r][c+1] = new_mat[r+1][c] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])

    elif shape == shapes[23]:
        if c==n-1 or c==n-2:
            return
        if mat[r][c+1] != -1 or mat[r][c+2] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r][c+1] = new_mat[r][c+2] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])

    elif shape == shapes[24]:
        if r==m-1 or r==m-2:
            return
        if mat[r+1][c] != -1 or mat[r+2][c] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = new_mat[r+2][c] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])
    
    elif shape == shapes[25]:
        if c == n-1:
            return
        if mat[r][c+1] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r][c+1] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])

    elif shape == shapes[26]:
        if r == m-1:
            return
        if mat[r+1][c] != -1:
            return
        new_mat = copy.deepcopy(mat)
        new_mat[r][c] = shape
        new_mat[r+1][c] = -2
        for s in range(27):
            generate(new_mat, i, shapes[s])

def give_coords(mat):
    # return format
    # -=> [ [[x01,y01],[x02,y02],[x03,y03],[x04,y04]] , [[x11,y11],[x12,y12],[x13,y13],[x13,y13]]]  ,..]
    out = []
    for r in range(m):
        for c in range(n):
            if mat[r][c] == -2:
                continue
            try:
                if mat[r][c] == shapes[0]:
                    out.append([[r, c], [r, c+1], [r, c+2], [r, c+3]])

                elif mat[r][c] == shapes[1]:
                    out.append([[r, c], [r+1, c], [r+2, c], [r+3, c]])

                elif mat[r][c] == shapes[2]:
                    out.append([[r, c], [r+1, c], [r+1, c-1], [r+1, c-2]])

                elif mat[r][c] == shapes[3]:
                    out.append([[r, c], [r+1, c], [r+1, c+1], [r+1, c+2]])

                elif mat[r][c] == shapes[4]:
                    out.append([[r, c], [r, c+1], [r, c+2], [r+1, c+2]])

                elif mat[r][c] == shapes[5]:
                    out.append([[r, c], [r+1, c], [r, c+1], [r, c+2]])

                elif mat[r][c] == shapes[6]:
                    out.append([[r, c], [r+1, c], [r+2, c], [r+2, c-1]])

                elif mat[r][c] == shapes[7]:
                    out.append([[r, c], [r+1, c], [r+2, c], [r+2, c+1]])

                elif mat[r][c] == shapes[8]:
                    out.append([[r, c], [r, c+1], [r+1, c+1], [r+2, c+1]])

                elif mat[r][c] == shapes[9]:
                    out.append([[r, c], [r, c+1], [r+1, c], [r+2, c]])

                elif mat[r][c] == shapes[10]:
                    out.append([[r, c], [r+1, c], [r+1, c-1], [r+2, c-1]])

                elif mat[r][c] == shapes[11]:
                    out.append([[r, c], [r+1, c], [r+1, c+1], [r+2, c+1]])

                elif mat[r][c] == shapes[12]:
                    out.append([[r, c], [r, c+1], [r+1, c+1], [r+1, c+2]])

                elif mat[r][c] == shapes[13]:
                    out.append([[r, c], [r, c+1], [r+1, c], [r+1, c-1]])

                elif mat[r][c] == shapes[14]:
                    out.append([[r, c], [r+1, c], [r+1, c+1], [r+1, c-1]])

                elif mat[r][c] == shapes[15]:
                    out.append([[r, c], [r, c+1], [r+1, c+1], [r, c+2]])

                elif mat[r][c] == shapes[16]:
                    out.append([[r, c], [r+1, c], [r+1, c-1], [r+2, c]])

                elif mat[r][c] == shapes[17]:
                    out.append([[r, c], [r+1, c], [r+1, c+1], [r+2, c]])

                elif mat[r][c] == shapes[18]:
                    out.append([[r, c], [r+1, c], [r+1, c+1], [r, c+1]])

                elif mat[r][c]==shapes[19]:
                    out.append([[r,c],[r+1,c],[r+1,c-1]])
                elif mat[r][c]==shapes[20]:
                    out.append([[r,c],[r+1,c],[r+1,c+1]])
                elif mat[r][c]==shapes[21]:
                    out.append([[r,c],[r,c+1],[r+1,c+1]])
                elif mat[r][c]==shapes[22]:
                    out.append([[r,c],[r+1,c],[r,c+1]])
                elif mat[r][c]==shapes[23]:
                    out.append([[r,c],[r,c+1],[r,c+2]])
                elif mat[r][c]==shapes[24]:
                    out.append([[r,c],[r+1,c],[r+2,c]])
                elif mat[r][c] == shapes[25]:
                    out.append([[r, c], [r, c+1]])

                elif mat[r][c] == shapes[26]:
                    out.append([[r, c], [r+1, c]])
            except:
                continue
    return out


def print_give_coords(coords, index):
    filename = os.path.join(output_folder, f"set_{index+1}.txt")
    with open(filename, 'w') as f:
        f.write(f"{m} {n} \n\n")
        for i in coords:
            try:
                f.write(f"{i[0][0]}, {i[0][1]},{i[1][0]}, {i[1][1]},{i[2][0]}, {i[2][1]},{i[3][0]}, {i[3][1]}\n")
            except:
                try:
                    f.write(f"{i[0][0]}, {i[0][1]},{i[1][0]}, {i[1][1]},{i[2][0]}, {i[2][1]}\n")
                except:
                    f.write(f"{i[0][0]}, {i[0][1]},{i[1][0]}, {i[1][1]}\n")

generate(matrix)

for index, mat in enumerate(done):
    print_give_coords(give_coords(mat), index) # generate textfiles
    # mat_print(mat) # print each matrix

print(count)