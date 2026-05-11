import os
import random
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from PIL import Image

# --- Configuration ---

IMAGE_DIR = './images'
LABEL_DIR = './labels'

# !-- IMPORTANT --!
# Update this list with your actual class names in the correct order.
# The index matches the class ID in your YOLO .txt files.
# Example: If '0' is 'person' and '1' is 'car', write:
# CLASS_NAMES = ['person', 'car', '...']
CLASS_NAMES = [
    'class_0', 'class_1', 'class_2', 'class_3', 'class_4', 
    'class_5', 'class_6', 'class_7', 'class_8', 'class_9'
] # <-- **** PUT YOUR CLASS NAMES HERE ****

# Colors for bounding boxes (will cycle through this list)
COLORS = [
    '#FF3838', '#FF9D97', '#FF701F', '#FFB21D', '#CFD231',
    '#48F90A', '#92CC17', '#3DDB86', '#1A9334', '#00D4BB'
]

# --- Setup the Plot ---

# You requested 2 rows and 4 columns
NUM_IMAGES_TO_PLOT = 8
GRID_ROWS = 2  # <-- Change: Set to 2 rows
GRID_COLS = 4  # <-- Change: Set to 4 columns

# Create the figure and axes
fig, axes = plt.subplots(GRID_ROWS, GRID_COLS, figsize=(GRID_COLS * 5, GRID_ROWS * 5))
# Flatten the axes array to make it easy to iterate over
axes = axes.flatten()

# --- Get Images ---

# Get a list of all valid image files
try:
    image_files = [
        f for f in os.listdir(IMAGE_DIR) 
        if f.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp'))
    ]
    
    if not image_files:
        print(f"Error: No images found in directory '{IMAGE_DIR}'")
        exit()
        
    # Select 8 random images (or fewer if you don't have 8)
    num_to_select = min(NUM_IMAGES_TO_PLOT, len(image_files))
    selected_images = random.sample(image_files, num_to_select)

except FileNotFoundError:
    print(f"Error: Image directory not found at '{IMAGE_DIR}'")
    print("Please make sure your 'images' folder is in the same directory as the script.")
    exit()
except Exception as e:
    print(f"An error occurred while reading images: {e}")
    exit()

# --- Plotting Loop ---

for i, img_name in enumerate(selected_images):
    ax = axes[i] # Get the current subplot
    
    # --- Load Image ---
    img_path = os.path.join(IMAGE_DIR, img_name)
    try:
        img = Image.open(img_path)
    except Exception as e:
        print(f"Error opening image {img_path}: {e}")
        ax.set_title(f"Failed to load {img_name}")
        ax.axis('off')
        continue
        
    ax.imshow(img)
    ax.set_title(img_name, fontsize=10)
    img_w, img_h = img.size
    
    # --- Load Label ---
    label_name = os.path.splitext(img_name)[0] + '.txt'
    label_path = os.path.join(LABEL_DIR, label_name)
    
    if not os.path.exists(label_path):
        # No label file, just show the image
        ax.axis('off')
        continue

    # --- Read and Draw Bounding Boxes ---
    try:
        with open(label_path, 'r') as f:
            for line in f:
                # Parse YOLO format: <class_id> <x_center> <y_center> <width> <height>
                parts = line.strip().split()
                if len(parts) != 5:
                    print(f"Warning: Skipping malformed line in {label_name}: {line}")
                    continue
                    
                class_id = int(parts[0])
                x_c_norm = float(parts[1])
                y_c_norm = float(parts[2])
                w_norm = float(parts[3])
                h_norm = float(parts[4])
                
                # Convert normalized YOLO coords to absolute pixel coords
                box_w = w_norm * img_w
                box_h = h_norm * img_h
                x_min = (x_c_norm * img_w) - (box_w / 2)
                y_min = (y_c_norm * img_h) - (box_h / 2)
                
                # Get class name and color
                if class_id < len(CLASS_NAMES):
                    class_name = CLASS_NAMES[class_id]
                else:
                    class_name = f'ID: {class_id}' # Fallback if CLASS_NAMES is not set
                
                color = COLORS[class_id % len(COLORS)]
                
                # Create the rectangle patch
                rect = patches.Rectangle(
                    (x_min, y_min), 
                    box_w, 
                    box_h, 
                    linewidth=2, 
                    edgecolor=color, 
                    facecolor='none'
                )
                
                # Add the patch to the subplot
                ax.add_patch(rect)
                
                # Add the class label text
                ax.text(
                    x_min, 
                    y_min, 
                    class_name,
                    color='white',
                    fontsize=9,
                    bbox=dict(facecolor=color, alpha=0.7, pad=0.2, edgecolor='none')
                )
                
    except Exception as e:
        print(f"Error processing label file {label_path}: {e}")

    ax.axis('off') # Hide the x/y axes

# --- Clean up unused plots (if any) ---
# This loop will now run from 8 to 8, so it won't do anything,
# which is correct since all 8 plots are used.
for i in range(num_to_select, GRID_ROWS * GRID_COLS):
    axes[i].axis('off')

# --- Show the final plot ---
plt.tight_layout(pad=1.0)
plt.show()

print(f"Done plotting {num_to_select} images.")
