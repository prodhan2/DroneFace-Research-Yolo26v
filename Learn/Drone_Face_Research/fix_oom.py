#!/usr/bin/env python3
"""
🔧 CUDA OOM Fix Script
======================
এই script টি checkpoint থেকে batch size reset করবে এবং 
GPU memory clear করবে।

Usage:
    python fix_oom.py
"""

import torch
import gc
from pathlib import Path

print('=' * 60)
print('  🔧 CUDA OOM Fix Script')
print('=' * 60)

# Clear GPU memory
if torch.cuda.is_available():
    torch.cuda.empty_cache()
    gc.collect()
    
    gpu_name = torch.cuda.get_device_name(0)
    total_mb = torch.cuda.get_device_properties(0).total_memory // (1024**2)
    free_mb = torch.cuda.mem_get_info()[0] // (1024**2)
    
    print(f'  GPU        : {gpu_name}')
    print(f'  Total VRAM : {total_mb} MB')
    print(f'  Free VRAM  : {free_mb} MB')
    print(f'  ✅ GPU memory cleared!')
else:
    print('  ⚠️  No GPU found')

print('=' * 60)
print()

# Find all checkpoint files
checkpoint_dirs = [
    'runs/detect/results/ablation/Exp1_Vanilla/weights',
    'runs/detect/results/ablation/Exp2_P2Head/weights',
    'runs/detect/results/ablation/Exp3_CBAM/weights',
    'runs/detect/results/ablation/Exp4_BiFPN/weights',
    'runs/detect/results/ablation/Exp5_WiseIoU/weights',
    'runs/detect/results/ablation/Exp6_FaceDrone26/weights',
]

print('📋 Checking checkpoints...')
print()

for ckpt_dir in checkpoint_dirs:
    ckpt_path = Path(ckpt_dir) / 'last.pt'
    if ckpt_path.exists():
        try:
            # Load checkpoint
            ckpt = torch.load(ckpt_path, map_location='cpu')
            
            # Check if batch size needs fixing
            old_batch = None
            if 'train_args' in ckpt and 'batch' in ckpt['train_args']:
                old_batch = ckpt['train_args']['batch']
            
            exp_name = ckpt_path.parent.parent.name
            
            if old_batch and old_batch > 4:
                print(f'  🔧 {exp_name}')
                print(f'     Old batch: {old_batch} → New batch: 4')
                
                # Update batch size
                ckpt['train_args']['batch'] = 4
                
                # Save checkpoint
                torch.save(ckpt, ckpt_path)
                print(f'     ✅ Updated!')
            else:
                print(f'  ✅ {exp_name}')
                print(f'     Batch: {old_batch or "N/A"} (OK)')
            
            print()
            
        except Exception as e:
            print(f'  ❌ Error loading {ckpt_path}: {e}')
            print()

print('=' * 60)
print('  ✅ Done!')
print('=' * 60)
print()
print('📝 Next steps:')
print('   1. Restart Jupyter kernel')
print('   2. Run train_ablation_v2.ipynb')
print('   3. Training will resume with batch=4')
print()
