#!/usr/bin/env python3
"""
Fix all experiments - restore correct epochs from checkpoints
"""

import json
import torch
import shutil
from pathlib import Path

def find_latest_checkpoint(exp_dir):
    """Find the latest checkpoint file"""
    weights_dir = exp_dir / 'weights'
    if not weights_dir.exists():
        return None, 0
    
    max_epoch = 0
    max_file = None
    
    # Check all epochX.pt files
    for ckpt_file in weights_dir.glob('epoch*.pt'):
        try:
            ckpt = torch.load(str(ckpt_file), map_location='cpu')
            epoch = ckpt.get('epoch', -1)
            if epoch > max_epoch:
                max_epoch = epoch
                max_file = ckpt_file
        except:
            pass
    
    return max_file, max_epoch

def fix_experiment(exp_name, exp_id):
    """Fix a single experiment"""
    base_dir = Path('runs/detect/results/ablation')
    exp_dir = base_dir / exp_name
    
    if not exp_dir.exists():
        print(f'  ⏭️  {exp_name}: Not started yet')
        return
    
    print(f'\n{"="*60}')
    print(f'  🔧 Fixing: {exp_name}')
    print(f'{"="*60}')
    
    # Find latest checkpoint
    latest_file, latest_epoch = find_latest_checkpoint(exp_dir)
    
    if latest_file is None:
        print(f'  ❌ No checkpoints found!')
        return
    
    print(f'  📁 Latest checkpoint: {latest_file.name}')
    print(f'  📊 Epoch: {latest_epoch}')
    
    # Restore last.pt
    last_pt = exp_dir / 'weights' / 'last.pt'
    if latest_file != last_pt:
        shutil.copy2(str(latest_file), str(last_pt))
        print(f'  ✅ Restored: {latest_file.name} → last.pt')
    
    # Load checkpoint for metrics
    ckpt = torch.load(str(latest_file), map_location='cpu')
    best_fitness = ckpt.get('best_fitness', 0)
    
    # Update state.json
    state_file = exp_dir / 'state.json'
    if state_file.exists():
        state = json.loads(state_file.read_text())
    else:
        state = {}
    
    # Determine status
    if latest_epoch >= 100:
        status = 'done'
        print(f'  ✅ Status: COMPLETE')
    else:
        status = 'running'
        print(f'  ⚡ Status: RESUME from epoch {latest_epoch}')
        print(f'  📈 Remaining: {100 - latest_epoch} epochs')
    
    state.update({
        'status': status,
        'exp_id': exp_id,
        'exp_name': exp_name,
        'last_epoch': latest_epoch,
        'total_epochs': 100,
        'best_fitness': round(best_fitness, 4),
        'dataset': 'datasets/wider_face.yaml',
    })
    
    state_file.write_text(json.dumps(state, indent=2))
    print(f'  ✅ Updated state.json')

def main():
    print('='*60)
    print('  🔧 FIX ALL EXPERIMENTS')
    print('='*60)
    
    experiments = [
        (1, 'Exp1_Vanilla'),
        (2, 'Exp2_P2Head'),
        (3, 'Exp3_CBAM'),
        (4, 'Exp4_BiFPN'),
        (5, 'Exp5_WiseIoU'),
        (6, 'Exp6_FaceDrone26'),
    ]
    
    for exp_id, exp_name in experiments:
        fix_experiment(exp_name, exp_id)
    
    print(f'\n{"="*60}')
    print('  ✅ ALL EXPERIMENTS FIXED!')
    print('='*60)
    print()
    print('Next steps:')
    print('  1. Kernel → Restart Kernel')
    print('  2. Run All')
    print()

if __name__ == '__main__':
    main()
