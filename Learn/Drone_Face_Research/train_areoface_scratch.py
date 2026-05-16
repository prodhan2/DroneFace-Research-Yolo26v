#!/usr/bin/env python3
"""
Train from Scratch with AreoFace-RU Dataset
============================================

AreoFace-RU দিয়ে scratch থেকে train করা হচ্ছে।
Fine-tuning এর চেয়ে better results expected!

Dataset: AreoFace-RU (1,048 train, 271 valid, 282 test)
Base: YOLO11n pretrained weights
Expected: 0.60-0.65 mAP@50
"""

import torch
import sys
from pathlib import Path
from ultralytics import YOLO

def main():
    print('\n' + '=' * 70)
    print('  🚀 TRAINING FROM SCRATCH — AreoFace-RU Dataset')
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
            SAFE_BATCH = 8
        elif total_mb <= 6144:
            SAFE_BATCH = 12
        elif total_mb <= 8192:
            SAFE_BATCH = 16
        else:
            SAFE_BATCH = 24
        
        print(f'\n✅ GPU: {gpu_name} ({total_mb} MB)')
        print(f'✅ Batch size: {SAFE_BATCH}')
    else:
        SAFE_BATCH = 8
        print('\n⚠️  No GPU, using CPU')
    
    # Configuration
    BASE_MODEL = 'yolo11n.pt'  # Pretrained YOLO11n
    DATASET_YAML = 'datasets/AreoFace-RU/data.yaml'
    EPOCHS = 100
    PROJECT = 'results/areoface_scratch'
    NAME = 'exp1_baseline'
    
    print(f'\n📋 Configuration:')
    print(f'   Base: YOLO11n (pretrained)')
    print(f'   Dataset: AreoFace-RU')
    print(f'   Train: 1,048 images')
    print(f'   Valid: 271 images')
    print(f'   Test: 282 images')
    print(f'   Epochs: {EPOCHS}')
    print(f'   LR: 0.001 (standard)')
    print(f'   Freeze: 0 (no freezing)')
    print(f'   Batch: {SAFE_BATCH}')
    
    # Check for resume
    run_dir = Path('runs/detect') / PROJECT / NAME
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
    
    # Check dataset exists
    if not Path(DATASET_YAML).exists():
        print(f'\n❌ Dataset not found: {DATASET_YAML}')
        print('   Please check the path.')
        return
    
    # Start Training
    print('\n' + '=' * 70)
    print('  🚀 Starting Training from Scratch...')
    print('=' * 70)
    print('\n⏱️  Expected time: 30-40 minutes')
    print('📊 Expected mAP@50: 0.60-0.65 (better than fine-tuning!)\n')
    
    try:
        torch.cuda.empty_cache()
        
        if should_resume:
            print('📂 Loading checkpoint...')
            model = YOLO(str(last_pt))
            print('✅ Checkpoint loaded, resuming training...\n')
            results = model.train(resume=True)
        else:
            print('📂 Loading pretrained YOLO11n...')
            model = YOLO(BASE_MODEL)
            print('✅ Model loaded, starting training...\n')
            
            results = model.train(
                data=DATASET_YAML,
                epochs=EPOCHS,
                imgsz=640,
                batch=SAFE_BATCH,
                device=0,
                optimizer='AdamW',
                lr0=0.001,      # Standard LR (not fine-tuning)
                lrf=0.01,
                freeze=0,       # No freezing (train all layers)
                warmup_epochs=3,
                patience=20,
                save_period=10,
                project=PROJECT,
                name=NAME,
                exist_ok=True,
                # Loss weights
                box=7.5,
                cls=0.5,
                dfl=1.5,
                # Augmentation
                mosaic=0.9,
                mixup=0.15,
                degrees=15.0,
                scale=0.7,
                fliplr=0.5,
                hsv_h=0.02,
                hsv_s=0.8,
                hsv_v=0.5,
                # Performance
                amp=True,
                workers=4,
                verbose=True,
            )
        
        # Extract results
        print('\n' + '=' * 70)
        print('  ✅ TRAINING COMPLETE!')
        print('=' * 70)
        
        try:
            map50 = float(results.results_dict.get('metrics/mAP50(B)', 0))
            map95 = float(results.results_dict.get('metrics/mAP50-95(B)', 0))
            precision = float(results.results_dict.get('metrics/precision(B)', 0))
            recall = float(results.results_dict.get('metrics/recall(B)', 0))
            
            print(f'\n📊 Final Results:')
            print(f'   mAP@50:    {map50:.4f}')
            print(f'   mAP@50-95: {map95:.4f}')
            print(f'   Precision: {precision:.4f}')
            print(f'   Recall:    {recall:.4f}')
            
            # Compare with fine-tuning
            finetuned_map50 = 0.5294
            improvement = ((map50 - finetuned_map50) / finetuned_map50) * 100
            
            print(f'\n📈 Comparison:')
            print(f'   Fine-tuned:        {finetuned_map50:.4f}')
            print(f'   Scratch (this):    {map50:.4f}')
            print(f'   Improvement:       {improvement:+.2f}%')
            
            if map50 > finetuned_map50:
                print('\n🎉 SUCCESS! Scratch training is BETTER than fine-tuning!')
            else:
                print('\n⚠️  Scratch training did not improve over fine-tuning.')
            
            # Compare with base Exp3_CBAM
            base_map50 = 0.6633
            vs_base = ((map50 - base_map50) / base_map50) * 100
            
            print(f'\n📊 vs Base Model (Exp3_CBAM):')
            print(f'   Base (WIDER Face): {base_map50:.4f}')
            print(f'   This (AreoFace):   {map50:.4f}')
            print(f'   Difference:        {vs_base:+.2f}%')
            
        except Exception as e:
            print(f'\n⚠️  Could not extract metrics: {e}')
        
        print(f'\n📁 Model saved: {run_dir}/weights/best.pt')
        print('\n→ Use this model for drone face detection!')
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
