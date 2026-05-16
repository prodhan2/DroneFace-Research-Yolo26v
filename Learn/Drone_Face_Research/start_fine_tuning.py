#!/usr/bin/env python3
"""
Fine-tuning Starter Script
===========================

এই script দিয়ে directly terminal থেকে fine-tuning শুরু করতে পারবেন।
Epoch progress real-time দেখতে পারবেন।

Usage:
    python start_fine_tuning.py
"""

import torch
import sys
from pathlib import Path
from ultralytics import YOLO

def main():
    print('\n' + '=' * 70)
    print('  🎯 FINE-TUNING — Real-world Dataset')
    print('=' * 70)
    
    # GPU Setup
    torch.cuda.empty_cache()
    torch.backends.cudnn.benchmark = False
    torch.backends.cudnn.deterministic = True
    
    if torch.cuda.is_available():
        gpu_name = torch.cuda.get_device_name(0)
        total_mb = torch.cuda.get_device_properties(0).total_memory // (1024**2)
        
        # Auto batch size
        if total_mb <= 4096:
            SAFE_BATCH = 4
        elif total_mb <= 6144:
            SAFE_BATCH = 6
        elif total_mb <= 8192:
            SAFE_BATCH = 8
        else:
            SAFE_BATCH = 12
        
        print(f'\n✅ GPU: {gpu_name} ({total_mb} MB)')
        print(f'✅ Batch size: {SAFE_BATCH}')
    else:
        SAFE_BATCH = 4
        print('\n⚠️  No GPU, using CPU')
    
    # Configuration
    BASE_MODEL = 'runs/detect/results/ablation/Exp3_CBAM/weights/best.pt'
    DATASET_YAML = 'datasets/AreoFace-RU/data.yaml'
    EPOCHS = 50
    PROJECT = 'results/fine_tuning'
    NAME = 'areoface_finetune'
    
    print(f'\n📋 Configuration:')
    print(f'   Base: Exp3_CBAM (0.6633 mAP@50)')
    print(f'   Dataset: AreoFace-RU (1,048 train images)')
    print(f'   Epochs: {EPOCHS}')
    print(f'   LR: 0.0001 (10x lower)')
    print(f'   Freeze: First 10 layers')
    print(f'   Batch: {SAFE_BATCH}')
    
    # Check for resume
    run_dir = Path(PROJECT) / NAME
    last_pt = run_dir / 'weights' / 'last.pt'
    
    should_resume = False
    if last_pt.exists():
        try:
            ckpt = torch.load(str(last_pt), map_location='cpu')
            epoch = ckpt.get('epoch', -1)
            if 0 < epoch < EPOCHS:
                should_resume = True
                print(f'\n⚡ RESUMING from epoch {epoch}/{EPOCHS}')
            elif epoch >= EPOCHS:
                print(f'\n✅ Training already complete (epoch {epoch})')
                print('   Run evaluation instead.')
                return
        except Exception as e:
            print(f'\n⚠️  Could not read checkpoint: {e}')
    
    # Check base model exists
    if not Path(BASE_MODEL).exists():
        print(f'\n❌ Base model not found: {BASE_MODEL}')
        print('   Please check the path.')
        return
    
    # Check dataset exists
    if not Path(DATASET_YAML).exists():
        print(f'\n❌ Dataset not found: {DATASET_YAML}')
        print('   Please check the path.')
        return
    
    # Start Training
    print('\n' + '=' * 70)
    print('  🚀 Starting Fine-tuning...')
    print('=' * 70)
    print('\n⏱️  This will take 2-4 hours. You will see epoch progress below.\n')
    
    try:
        torch.cuda.empty_cache()
        
        if should_resume:
            print('📂 Loading checkpoint...')
            model = YOLO(str(last_pt))
            print('✅ Checkpoint loaded, resuming training...\n')
            results = model.train(resume=True)
        else:
            print('📂 Loading base model...')
            model = YOLO(BASE_MODEL)
            print('✅ Base model loaded, starting training...\n')
            
            results = model.train(
                data=DATASET_YAML,
                epochs=EPOCHS,
                imgsz=640,
                batch=SAFE_BATCH,
                device=0,
                optimizer='AdamW',
                lr0=0.0001,
                lrf=0.001,
                freeze=10,
                warmup_epochs=3,
                patience=15,
                save_period=5,
                project=PROJECT,
                name=NAME,
                exist_ok=True,
                box=7.5,
                cls=0.5,
                dfl=1.5,
                mosaic=0.9,
                mixup=0.15,
                degrees=15.0,
                scale=0.7,
                fliplr=0.5,
                hsv_h=0.02,
                hsv_s=0.8,
                hsv_v=0.5,
                amp=True,
                workers=4,
                verbose=True,  # Show detailed progress
            )
        
        # Extract results
        print('\n' + '=' * 70)
        print('  ✅ FINE-TUNING COMPLETE!')
        print('=' * 70)
        
        try:
            map50 = float(results.results_dict.get('metrics/mAP50(B)', 0))
            map95 = float(results.results_dict.get('metrics/mAP50-95(B)', 0))
            
            print(f'\n📊 Results:')
            print(f'   mAP@50:    {map50:.4f}')
            print(f'   mAP@50-95: {map95:.4f}')
            
            base_map50 = 0.6633
            improvement = ((map50 - base_map50) / base_map50) * 100
            
            print(f'\n📈 Improvement:')
            print(f'   Base:       {base_map50:.4f}')
            print(f'   Fine-tuned: {map50:.4f}')
            print(f'   Gain:       {improvement:+.2f}%')
            
            if improvement > 2:
                print('\n🎉 Excellent! Significant improvement!')
            elif improvement > 0:
                print('\n✅ Good! Positive improvement.')
            else:
                print('\n⚠️  No improvement. Consider adjusting parameters.')
        except Exception as e:
            print(f'\n⚠️  Could not extract metrics: {e}')
        
        print(f'\n📁 Model saved: {run_dir}/weights/best.pt')
        print('\n→ Run evaluation to compare with base model')
        print('=' * 70)
        
        torch.cuda.empty_cache()
        
    except KeyboardInterrupt:
        print('\n\n⚠️  Training interrupted by user!')
        print('   Progress has been saved.')
        print('   Run this script again to resume.')
        
    except RuntimeError as ex:
        err = str(ex)
        torch.cuda.empty_cache()
        
        print('\n' + '=' * 70)
        print('  ❌ ERROR')
        print('=' * 70)
        
        if 'CUDA out of memory' in err:
            print(f'\nGPU out of memory!')
            print(f'Solution: Edit this script and reduce SAFE_BATCH to {SAFE_BATCH//2}')
        elif 'cuDNN' in err:
            print(f'\ncuDNN error!')
            print(f'Solution: Run this script again')
        else:
            print(f'\nError: {ex}')
        
        print('=' * 70)
        sys.exit(1)
    
    except Exception as ex:
        print(f'\n\n❌ Unexpected error: {ex}')
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\n\n⚠️  Interrupted by user')
        sys.exit(0)
