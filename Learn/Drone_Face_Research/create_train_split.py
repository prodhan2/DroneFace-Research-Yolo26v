#!/usr/bin/env python3
"""
Create Train Split for Real_world_test_set
===========================================

Current structure:
- valid: 758 images
- test: 1,377 images
- Total: 2,135 images

Target structure (70/15/15 split):
- train: ~1,495 images (70%)
- valid: ~320 images (15%)
- test: ~320 images (15%)
"""

import os
import shutil
import random
from pathlib import Path
from tqdm import tqdm

def create_train_split():
    print('\n' + '=' * 70)
    print('  📊 Creating Train Split for Real_world_test_set')
    print('=' * 70)
    
    # Paths
    dataset_dir = Path('datasets/Real_world_test_set')
    valid_dir = dataset_dir / 'valid'
    test_dir = dataset_dir / 'test'
    train_dir = dataset_dir / 'train'
    
    # Check if train already exists
    if train_dir.exists():
        print(f'\n⚠️  Train directory already exists!')
        response = input('   Delete and recreate? (yes/no): ')
        if response.lower() != 'yes':
            print('   Aborted.')
            return
        shutil.rmtree(train_dir)
    
    # Create train directories
    (train_dir / 'images').mkdir(parents=True, exist_ok=True)
    (train_dir / 'labels').mkdir(parents=True, exist_ok=True)
    
    print(f'\n📁 Current structure:')
    
    # Collect all images
    all_images = []
    
    # From valid
    valid_images = list((valid_dir / 'images').glob('*.jpg'))
    print(f'   Valid: {len(valid_images)} images')
    all_images.extend([(img, 'valid') for img in valid_images])
    
    # From test
    test_images = list((test_dir / 'images').glob('*.jpg'))
    print(f'   Test: {len(test_images)} images')
    all_images.extend([(img, 'test') for img in test_images])
    
    total = len(all_images)
    print(f'   Total: {total} images')
    
    # Shuffle
    random.seed(42)
    random.shuffle(all_images)
    
    # Calculate splits (70/15/15)
    train_count = int(total * 0.70)
    valid_count = int(total * 0.15)
    test_count = total - train_count - valid_count
    
    print(f'\n🎯 Target split (70/15/15):')
    print(f'   Train: {train_count} images ({train_count/total*100:.1f}%)')
    print(f'   Valid: {valid_count} images ({valid_count/total*100:.1f}%)')
    print(f'   Test: {test_count} images ({test_count/total*100:.1f}%)')
    
    # Split data
    train_data = all_images[:train_count]
    valid_data = all_images[train_count:train_count+valid_count]
    test_data = all_images[train_count+valid_count:]
    
    print(f'\n📦 Moving files...')
    
    # Create temporary backup directories
    print(f'\n   Creating temporary backup...')
    backup_dir = dataset_dir / '_backup_temp'
    if backup_dir.exists():
        shutil.rmtree(backup_dir)
    
    backup_valid = backup_dir / 'valid'
    backup_test = backup_dir / 'test'
    
    shutil.copytree(valid_dir, backup_valid)
    shutil.copytree(test_dir, backup_test)
    print(f'   ✅ Backup created')
    
    # Now we can safely delete and recreate
    print(f'\n   Clearing old directories...')
    shutil.rmtree(valid_dir)
    shutil.rmtree(test_dir)
    
    # Recreate directories
    (train_dir / 'images').mkdir(parents=True, exist_ok=True)
    (train_dir / 'labels').mkdir(parents=True, exist_ok=True)
    (valid_dir / 'images').mkdir(parents=True, exist_ok=True)
    (valid_dir / 'labels').mkdir(parents=True, exist_ok=True)
    (test_dir / 'images').mkdir(parents=True, exist_ok=True)
    (test_dir / 'labels').mkdir(parents=True, exist_ok=True)
    
    # Move to train
    print(f'\n   Creating train set ({len(train_data)} images)...')
    for img_path, source in tqdm(train_data, desc='   Train'):
        # Get source from backup
        backup_source = backup_dir / source
        
        # Copy image
        backup_img = backup_source / 'images' / img_path.name
        if backup_img.exists():
            shutil.copy2(backup_img, train_dir / 'images' / img_path.name)
        
        # Copy label
        label_name = img_path.stem + '.txt'
        backup_label = backup_source / 'labels' / label_name
        if backup_label.exists():
            shutil.copy2(backup_label, train_dir / 'labels' / label_name)
    
    # Move to valid
    print(f'\n   Creating valid set ({len(valid_data)} images)...')
    for img_path, source in tqdm(valid_data, desc='   Valid'):
        # Get source from backup
        backup_source = backup_dir / source
        
        # Copy image
        backup_img = backup_source / 'images' / img_path.name
        if backup_img.exists():
            shutil.copy2(backup_img, valid_dir / 'images' / img_path.name)
        
        # Copy label
        label_name = img_path.stem + '.txt'
        backup_label = backup_source / 'labels' / label_name
        if backup_label.exists():
            shutil.copy2(backup_label, valid_dir / 'labels' / label_name)
    
    # Move to test
    print(f'\n   Creating test set ({len(test_data)} images)...')
    for img_path, source in tqdm(test_data, desc='   Test'):
        # Get source from backup
        backup_source = backup_dir / source
        
        # Copy image
        backup_img = backup_source / 'images' / img_path.name
        if backup_img.exists():
            shutil.copy2(backup_img, test_dir / 'images' / img_path.name)
        
        # Copy label
        label_name = img_path.stem + '.txt'
        backup_label = backup_source / 'labels' / label_name
        if backup_label.exists():
            shutil.copy2(backup_label, test_dir / 'labels' / label_name)
    
    # Clean up backup
    print(f'\n   Cleaning up backup...')
    shutil.rmtree(backup_dir)
    print(f'   ✅ Backup removed')
    
    # Update data.yaml
    print(f'\n📝 Updating data.yaml...')
    
    yaml_content = f"""path: {dataset_dir.absolute()}

train: train/images
val: valid/images
test: test/images

nc: 1
names: ['face']

# Dataset split:
# Train: {train_count} images ({train_count/total*100:.1f}%)
# Valid: {valid_count} images ({valid_count/total*100:.1f}%)
# Test: {test_count} images ({test_count/total*100:.1f}%)
# Total: {total} images

roboflow:
  workspace: ariful-islam-ixuhy
  project: my-first-project-wjeub
  version: 3
  license: CC BY 4.0
  url: https://universe.roboflow.com/ariful-islam-ixuhy/my-first-project-wjeub/dataset/3
"""
    
    with open(dataset_dir / 'data.yaml', 'w') as f:
        f.write(yaml_content)
    
    # Verify
    print(f'\n✅ Verification:')
    print(f'   Train images: {len(list((train_dir / "images").glob("*.jpg")))}')
    print(f'   Train labels: {len(list((train_dir / "labels").glob("*.txt")))}')
    print(f'   Valid images: {len(list((valid_dir / "images").glob("*.jpg")))}')
    print(f'   Valid labels: {len(list((valid_dir / "labels").glob("*.txt")))}')
    print(f'   Test images: {len(list((test_dir / "images").glob("*.jpg")))}')
    print(f'   Test labels: {len(list((test_dir / "labels").glob("*.txt")))}')
    
    print('\n' + '=' * 70)
    print('  ✅ TRAIN SPLIT CREATED SUCCESSFULLY!')
    print('=' * 70)
    print(f'\n📁 Dataset structure:')
    print(f'   {dataset_dir}/')
    print(f'   ├── train/        ({train_count} images)')
    print(f'   ├── valid/        ({valid_count} images)')
    print(f'   └── test/         ({test_count} images)')
    print(f'\n📊 Ready for training!')
    print('=' * 70)

if __name__ == '__main__':
    try:
        create_train_split()
    except KeyboardInterrupt:
        print('\n\n⚠️  Interrupted by user')
    except Exception as e:
        print(f'\n\n❌ Error: {e}')
        import traceback
        traceback.print_exc()
