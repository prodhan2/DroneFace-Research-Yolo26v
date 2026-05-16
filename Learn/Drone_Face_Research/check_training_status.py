#!/usr/bin/env python3
"""
Fine-tuning Training Status Checker
====================================

এই script দিয়ে check করতে পারবেন:
- Training complete হয়েছে কিনা
- কোন epoch পর্যন্ত হয়েছে
- কোন files তৈরি হয়েছে
- Cell 2 run করা যাবে কিনা

Usage:
    python check_training_status.py
"""

import json
from pathlib import Path
from datetime import datetime

def check_training_status():
    """Check fine-tuning training status"""
    
    print('\n' + '=' * 70)
    print('  🔍 FINE-TUNING TRAINING STATUS')
    print('=' * 70)
    
    # Paths
    run_dir = Path('runs/detect/results/fine_tuning/realworld_finetune')
    weights_dir = run_dir / 'weights'
    best_pt = weights_dir / 'best.pt'
    last_pt = weights_dir / 'last.pt'
    state_json = run_dir / 'state.json'
    results_csv = run_dir / 'results.csv'
    
    # Check if directory exists
    if not run_dir.exists():
        print('\n❌ Training directory not found!')
        print(f'   Expected: {run_dir}')
        print('\n⚠️  Training has not started yet.')
        print('\n📝 To start training:')
        print('   1. Open: fine_tune_realworld_v2.ipynb')
        print('   2. Kernel → Restart Kernel')
        print('   3. Run Cell 1')
        print('=' * 70)
        return
    
    print(f'\n📁 Training directory: {run_dir}')
    
    # Check state.json
    if state_json.exists():
        try:
            with open(state_json) as f:
                state = json.load(f)
            
            status = state.get('status', 'unknown')
            last_epoch = state.get('last_epoch', 0)
            total_epochs = state.get('total_epochs', 50)
            
            print(f'\n📊 State: {status}')
            print(f'   Epoch: {last_epoch}/{total_epochs}')
            
            if status == 'error':
                error = state.get('error', 'Unknown error')
                print(f'\n❌ Error: {error}')
                print('\n⚠️  Training failed!')
                print('\n📝 To fix:')
                print('   1. Check: docs/guides/FINE_TUNING_ERROR_FIX.md')
                print('   2. Kernel → Restart Kernel')
                print('   3. Run Cell 1 again')
                print('=' * 70)
                return
            
        except Exception as e:
            print(f'\n⚠️  Could not read state.json: {e}')
    
    # Check weights directory
    if not weights_dir.exists():
        print('\n⚠️  Weights directory not found')
        print('   Training may have just started...')
    else:
        print(f'\n📁 Weights directory: {weights_dir}')
        
        # List all checkpoint files
        checkpoints = sorted(weights_dir.glob('*.pt'))
        
        if checkpoints:
            print(f'\n✅ Found {len(checkpoints)} checkpoint(s):')
            for ckpt in checkpoints:
                size_mb = ckpt.stat().st_size / (1024 * 1024)
                mtime = datetime.fromtimestamp(ckpt.stat().st_mtime)
                print(f'   - {ckpt.name:<15} ({size_mb:>6.1f} MB)  {mtime.strftime("%Y-%m-%d %H:%M:%S")}')
        else:
            print('\n⚠️  No checkpoint files found')
            print('   Training may be in progress...')
    
    # Check best.pt
    print('\n' + '-' * 70)
    if best_pt.exists():
        size_mb = best_pt.stat().st_size / (1024 * 1024)
        mtime = datetime.fromtimestamp(best_pt.stat().st_mtime)
        
        print('\n✅ TRAINING COMPLETE!')
        print(f'\n📦 Best model:')
        print(f'   Path: {best_pt}')
        print(f'   Size: {size_mb:.1f} MB')
        print(f'   Date: {mtime.strftime("%Y-%m-%d %H:%M:%S")}')
        
        print('\n🎯 Next steps:')
        print('   1. Open: fine_tune_realworld_v2.ipynb')
        print('   2. Run Cell 2 (Evaluation)')
        print('   3. Compare base vs fine-tuned model')
        
    elif last_pt.exists():
        # Training in progress
        try:
            import torch
            ckpt = torch.load(str(last_pt), map_location='cpu')
            epoch = ckpt.get('epoch', -1)
            
            print('\n⏳ TRAINING IN PROGRESS')
            print(f'\n📊 Current epoch: {epoch}/50')
            print(f'   Progress: {(epoch/50)*100:.1f}%')
            
            if epoch > 0:
                remaining = 50 - epoch
                print(f'   Remaining: {remaining} epochs')
            
            print('\n⏱️  Please wait for training to complete...')
            print('   Expected time: 2-4 hours total')
            
        except Exception as e:
            print('\n⏳ TRAINING IN PROGRESS')
            print(f'\n⚠️  Could not read checkpoint: {e}')
            print('\n⏱️  Please wait for training to complete...')
    
    else:
        print('\n⚠️  TRAINING NOT STARTED OR JUST STARTED')
        print('\n📝 To start training:')
        print('   1. Open: fine_tune_realworld_v2.ipynb')
        print('   2. Kernel → Restart Kernel')
        print('   3. Run Cell 1')
        print('\n⏱️  Training will take 2-4 hours')
    
    # Check results.csv
    if results_csv.exists():
        print('\n' + '-' * 70)
        print('\n📊 Training metrics available:')
        print(f'   {results_csv}')
        
        try:
            with open(results_csv) as f:
                lines = f.readlines()
            
            if len(lines) > 1:
                print(f'\n   Total epochs logged: {len(lines) - 1}')
                
                # Show last few lines
                print('\n   Last 3 epochs:')
                for line in lines[-3:]:
                    print(f'   {line.strip()}')
        except Exception as e:
            print(f'   ⚠️  Could not read: {e}')
    
    print('\n' + '=' * 70)

if __name__ == '__main__':
    try:
        check_training_status()
    except KeyboardInterrupt:
        print('\n\n⚠️  Interrupted by user')
    except Exception as e:
        print(f'\n\n❌ Error: {e}')
        import traceback
        traceback.print_exc()
