import os
import shutil
from pathlib import Path
import argparse

def read_file_list(file_path):
    """Read image paths from a text file"""
    with open(file_path, 'r') as f:
        return [line.strip() for line in f.readlines() if line.strip()]

def create_dirs(base_dir, dirs):
    """Create necessary directories if they don't exist"""
    for d in dirs:
        os.makedirs(os.path.join(base_dir, d), exist_ok=True)

def reorganize_dataset(data_root, output_dir):
    # Define paths
    images_dir = os.path.join(data_root, 'images')
    labels_dir = os.path.join(data_root, 'labels')
    train_txt = os.path.join(data_root, 'train.txt')
    test_txt = os.path.join(data_root, 'test.txt')
    
    # Create output directory structure
    output_images = os.path.join(output_dir, 'images')
    output_labels = os.path.join(output_dir, 'labels')
    create_dirs(output_images, ['train', 'val'])
    create_dirs(output_labels, ['train', 'val'])
    
    # Read train/test splits
    train_files = read_file_list(train_txt)
    test_files = read_file_list(test_txt)
    
    print(f"Found {len(train_files)} training images and {len(test_files)} test images")
    
    # Function to process and copy files
    def process_files(file_list, split):
        for img_path in file_list:
            # Get relative path from data_root
            rel_path = os.path.relpath(img_path, start=data_root)
            
            # Get corresponding label path
            label_path = rel_path.replace('images', 'labels').replace('.jpg', '.txt')
            
            # Define source and destination paths
            src_img = os.path.join(data_root, rel_path)
            src_label = os.path.join(data_root, label_path)
            
            dst_img = os.path.join(output_images, split, os.path.basename(img_path))
            dst_label = os.path.join(output_labels, split, os.path.basename(label_path))
            
            # Copy files
            if os.path.exists(src_img):
                shutil.copy2(src_img, dst_img)
            if os.path.exists(src_label):
                shutil.copy2(src_label, dst_label)
    
    # Process train and test splits
    process_files(train_files, 'train')
    process_files(test_files, 'val')  # Using test set as validation set
    
    print("Dataset reorganization complete!")
    print(f"Training set: {len(os.listdir(os.path.join(output_images, 'train')))} images")
    print(f"Validation set: {len(os.listdir(os.path.join(output_images, 'val')))} images")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Reorganize dataset into YOLOv5 format')
    parser.add_argument('--data-root', type=str, default='data', help='Root directory of the dataset')
    parser.add_argument('--output-dir', type=str, default='data/yolov5_dataset', 
                       help='Output directory for reorganized dataset')
    
    args = parser.parse_args()
    
    print(f"Reorganizing dataset from {args.data_root} to {args.output_dir}")
    reorganize_dataset(args.data_root, args.output_dir)