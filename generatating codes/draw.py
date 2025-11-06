import os
import argparse
from PIL import Image, ImageDraw

# Define the color palette
color_palette = [
    "#FF5733", "#33FF57", "#3357FF", "#F1C40F", "#8E44AD", "#FF1493", "#60A561", "#FF8C00", 
    "#6A5ACD", "#00BFFF", "#FF4500", "#16A085", "#92DCE5", "#D64933", "#FF6F61", 
    "#FFD700", "#32CD32", "#FF69B4", "#BA55D3", "#20B2AA", "#B22222", "#FF6347", "#3CB371", 
    "#8A2BE2", "#FFDAB9", "#7FFF00", "#FFB6C1", "#ADFF2F", "#F08080", "#DDA0DD"
]

# Function to read the grid size and coordinates from a file
def read_grid_data(file_path):
    with open(file_path, 'r') as file:
        lines = file.readlines()
        
    # First line is the grid size
    grid_size = tuple(map(int, lines[0].strip().split()))
    
    # Skip the blank line
    data_lines = [line.strip() for line in lines[2:] if line.strip()]
    
    # Parse the coordinate sets
    coordinate_sets = []
    for line in data_lines:
        coords = list(map(int, line.split(',')))
        coordinate_sets.append([(coords[i], coords[i + 1]) for i in range(0, len(coords), 2)])
    
    return grid_size, coordinate_sets

# Function to create and draw the grid with colored cells
def create_grid_image(grid_size, coordinate_sets, cell_size=50, padding=10):
    block_padding = max(1, int(cell_size * 0.1))  # Adjust block padding relative to cell size (10% of cell size)
    grid_line_width = max(1, int(cell_size * 0.04))  # Adjust grid line width relative to cell size (4% of cell size)

    m, n = grid_size
    # Calculate image size based on grid size and padding
    img_width = n * cell_size + 2 * padding
    img_height = m * cell_size + 2 * padding
    
    # Create a blank image with white background
    img = Image.new("RGB", (img_width, img_height), "white")
    draw = ImageDraw.Draw(img)

    # Draw the grid lines
    for i in range(m + 1):
        draw.line([(padding, i * cell_size + padding), 
                    (img_width - padding, i * cell_size + padding)], 
                   fill="black", width=grid_line_width)  # Horizontal lines
    for j in range(n + 1):
        draw.line([(j * cell_size + padding, padding), 
                    (j * cell_size + padding, img_height - padding)], 
                   fill="black", width=grid_line_width)  # Vertical lines

    # Helper function to check adjacency between two cells
    def are_cells_adjacent(cell1, cell2):
        (x1, y1), (x2, y2) = cell1, cell2
        # Check if cells are adjacent horizontally or vertically
        return (x1 == x2 and abs(y1 - y2) == 1) or (y1 == y2 and abs(x1 - x2) == 1)

    # Draw color blocks by checking pairs of adjacent cells
    for color_index, coord_set in enumerate(coordinate_sets):
        color = color_palette[color_index % len(color_palette)]

        # Sort coordinates to ensure proper pairing order
        coord_set = sorted(coord_set)

        drawn_cells = set()  # To avoid drawing the same cell multiple times
        for i in range(len(coord_set)):
            for j in range(i + 1, len(coord_set)):
                cell1, cell2 = coord_set[i], coord_set[j]

                if are_cells_adjacent(cell1, cell2):
                    # Draw the two cells as a connected block, remove padding on shared sides
                    x1, y1 = cell1
                    x2, y2 = cell2

                    # Determine if they are adjacent horizontally or vertically
                    if x1 == x2:  # Horizontally adjacent
                        left_x = min(y1, y2) * cell_size + padding + block_padding
                        right_x = (max(y1, y2) + 1) * cell_size + padding - block_padding
                        top_y = x1 * cell_size + padding + block_padding
                        bottom_y = top_y + cell_size - 2 * block_padding
                    else:  # Vertically adjacent
                        top_y = min(x1, x2) * cell_size + padding + block_padding
                        bottom_y = (max(x1, x2) + 1) * cell_size + padding - block_padding
                        left_x = y1 * cell_size + padding + block_padding
                        right_x = left_x + cell_size - 2 * block_padding

                    # Draw the connected block
                    draw.rectangle([left_x, top_y, right_x, bottom_y], fill=color)
                    
                    # Mark both cells as drawn
                    drawn_cells.add(cell1)
                    drawn_cells.add(cell2)

        # Draw any remaining cells that weren't part of any pair (isolated cells or previously drawn)
        for cell in coord_set:
            if cell not in drawn_cells:
                x, y = cell
                top_left = (y * cell_size + padding + block_padding, 
                            x * cell_size + padding + block_padding)
                bottom_right = (top_left[0] + cell_size - 2 * block_padding, 
                                top_left[1] + cell_size - 2 * block_padding)
                draw.rectangle([top_left, bottom_right], fill=color)

    return img

# Main function to handle folder input/output and process all .txt files
def process_folder(input_folder, output_folder, cell_size):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Get the total number of .txt files in the input folder
    total_files = sum(1 for file_name in os.listdir(input_folder) if file_name.endswith('.txt'))
    processed_files = 0

    # Loop through all .txt files in the input folder
    for file_name in os.listdir(input_folder):
        if file_name.endswith('.txt'):
            input_file_path = os.path.join(input_folder, file_name)
            output_file_name = os.path.splitext(file_name)[0] + ".png"  # Remove .txt and add .png
            output_file_path = os.path.join(output_folder, output_file_name)

            # Read the grid data from the input file
            grid_size, coordinate_sets = read_grid_data(input_file_path)

            # Create the grid image
            grid_image = create_grid_image(grid_size, coordinate_sets, cell_size=cell_size, padding=10)

            # Save the image to the output folder
            grid_image.save(output_file_path)
            print(f"Saved: {output_file_path}")

            # Increment the processed file count
            processed_files += 1

    # Return the count of processed files
    return f"Processed {processed_files} out of {total_files} files."

# Argument parser for command-line input
def main():
    parser = argparse.ArgumentParser(description="Process a folder of .txt files and generate corresponding grid images.")
    parser.add_argument('input_folder', type=str, help="Input folder containing .txt files")
    parser.add_argument('output_folder', type=str, help="Output folder where images will be saved")
    
    cell_size = 100

    args = parser.parse_args()
    # Process the folder with the specified cell size
    result_message = process_folder(args.input_folder, args.output_folder, cell_size)
    print(result_message)

if __name__ == "__main__":
    main()
