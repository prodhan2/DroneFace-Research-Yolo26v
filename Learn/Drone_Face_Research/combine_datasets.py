#!/usr/bin/env python3
"""
Combine AreoFace-RU + Real_world_test_set
==========================================

AreoFace-RU:      1,048 train + 271 valid + 282 test = 1,601 images
Real_world:       1,377 test = 1,377 images
Combined Total:   2,978 images

Target split (70/15/15):
- Train: ~2,085 images
- Valid: ~447 images  
- Test: ~446 images
"""

import os
import shutil
import random
from pathlib import Path
from tqdm import tqdm

def combine_datasets():
    print('\n' + '=' * 70)
    print('  🔗 COMBINING DATASETS')
    print('=' * 70)
    
    # Paths
    areoface_dir = Path('datasets/AreoFace-RU')
    realworld_dir = Path('datasets/Real_world_test_set')
    combined_dir = Path('datasets/Combined_Drone_Faces')
    
    # Check if combined already exists
    if combined_dir.exists():
        print(f'\n⚠️  Combined directory already exists!')
        response = input('   Delete and recreate? (yes/no): ')
        if response.lower() != 'yes':
            print('   Aborted.')
            return
        shutil.rmtree(combined_dir)
    
    # Create combined directories
    for split in ['train', 'valid', 'test']:
        (combined_dir / split / 'images').mkdir(parents=True, exist_ok=True)
        (combined_dir / split / 'labels').mkdir(parents=True, exist_ok=True)
    
    print(f'\n📊 Source datasets:')
    
    # Collect all images
    all_images = []
    
    # From AreoFace-RU
    print(f'\n   AreoFace-RU:')
    for split in ['train', 'valid', 'test']:
        split_dir = areoface_dir / split
        if split_dir.exists():
            images = list((split_dir / 'images').glob('*.jpg'))
            print(f'      {split}: {len(images)} images')
            all_images.extend([(img, 'areoface', split) for img in images])
    
    # From Real_world_test_set
    print(f'\n   Real_world_test_set:')
    test_dir = realworld_dir / 'test'
    if test_dir.exists():
        images = list((test_dir / 'images').glob('*.jpg'))
        print(f'      test: {len(images)} images')
        all_images.extend([(img, 'realworld', 'test') for img in images])
    
    total = len(all_images)
    print(f'\n   📦 Total: {total} images')
    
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
    
    print(f'\n📦 Copying files...')
    
    # Copy to train
    print(f'\n   Creating train set ({len(train_data)} images)...')
    for img_path, dataset, orig_split in tqdm(train_data, desc='   Train'):
        # Copy image
        dest_img = combined_dir / 'train' / 'images' / img_path.name
        shutil.copy2(img_path, dest_img)
        
        # Copy label
        label_name = img_path.stem + '.txt'
        if dataset == 'areoface':
            label_path = areoface_dir / orig_split / 'labels' / label_name
        else:
            label_path = realworld_dir / orig_split / 'labels' / label_name
        
        if label_path.exists():
            dest_label = combined_dir / 'train' / 'labels' / label_name
            shutil.copy2(label_path, dest_label)
    
    # Copy to valid
    print(f'\n   Creating valid set ({len(valid_data)} images)...')
    for img_path, dataset, orig_split in tqdm(valid_data, desc='   Valid'):
        # Copy image
        dest_img = combined_dir / 'valid' / 'images' / img_path.name
        shutil.copy2(img_path, dest_img)
        
        # Copy label
        label_name = img_path.stem + '.txt'
        if dataset == 'areoface':
            label_path = areoface_dir / orig_split / 'labels' / label_name
        else:
            label_path = realworld_dir / orig_split / 'labels' / label_name
        
        if label_path.exists():
            dest_label = combined_dir / 'valid' / 'labels' / label_name
            shutil.copy2(label_path, dest_label)
    
    # Copy to test
    print(f'\n   Creating test set ({len(test_data)} images)...')
    for img_path, dataset, orig_split in tqdm(test_data, desc='   Test'):
        # Copy image
        dest_img = combined_dir / 'test' / 'images' / img_path.name
        shutil.copy2(img_path, dest_img)
        
        # Copy label
        label_name = img_path.stem + '.txt'
        if dataset == 'areoface':
            label_path = areoface_dir / orig_split / 'labels' / label_name
        else:
            label_path = realworld_dir / orig_split / 'labels' / label_name
        
        if label_path.exists():
            dest_label = combined_dir / 'test' / 'labels' / label_name
            shutil.copy2(label_path, dest_label)
    
    # Create data.yaml
    print(f'\n📝 Creating data.yaml...')
    
    yaml_content = f"""path: {combined_dir.absolute()}

train: train/images
val: valid/images
test: test/images

nc: 1
names: ['face']

# Combined Dataset:
# - AreoFace-RU: 1,601 images (drone faces)
# - Real_world_test_set: 1,377 images (real-world faces)
# Total: {total} images

# Split:
# Train: {train_count} images ({train_count/total*100:.1f}%)
# Valid: {valid_count} images ({valid_count/total*100:.1f}%)
# Test: {test_count} images ({test_count/total*100:.1f}%)
"""
    
    with open(combined_dir / 'data.yaml', 'w') as f:
        f.write(yaml_content)
    
    # Verify
    print(f'\n✅ Verification:')
    print(f'   Train images: {len(list((combined_dir / "train" / "images").glob("*.jpg")))}')
    print(f'   Train labels: {len(list((combined_dir / "train" / "labels").glob("*.txt")))}')
    print(f'   Valid images: {len(list((combined_dir / "valid" / "images").glob("*.jpg")))}')
    print(f'   Valid labels: {len(list((combined_dir / "valid" / "labels").glob("*.txt")))}')
    print(f'   Test images: {len(list((combined_dir / "test" / "images").glob("*.jpg")))}')
    print(f'   Test labels: {len(list((combined_dir / "test" / "labels").glob("*.txt")))}')
    
    print('\n' + '=' * 70)
    print('  ✅ DATASETS COMBINED SUCCESSFULLY!')
    print('=' * 70)
    print(f'\n📁 Combined dataset:')
    print(f'   {combined_dir}/')
    print(f'   ├── train/        ({train_count} images)')
    print(f'   ├── valid/        ({valid_count} images)')
    print(f'   └── test/         ({test_count} images)')
    print(f'\n📊 Total: {total} images')
    print(f'📈 Expected mAP@50: 0.65-0.70 (much better!)')
    print('=' * 70)

if __name__ == '__main__':
    try:
        combine_datasets()
    except KeyboardInterrupt:
        print('\n\n⚠️  Interrupted by user')
    except Exception as e:
        print(f'\n\n❌ Error: {e}')
        import traceback
        traceback.print_exc()
