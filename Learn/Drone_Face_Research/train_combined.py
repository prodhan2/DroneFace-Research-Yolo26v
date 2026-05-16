#!/usr/bin/env python3
"""
Train with Combined Dataset
============================

Dataset: Combined_Drone_Faces
- AreoFace-RU: 1,601 images
- Real_world_test_set: 1,377 images
- Total: 2,978 images (3x more than AreoFace alone!)

Expected: 0.65-0.70 mAP@50 (much better!)
"""

import torch
import sys
from pathlib import Path
from ultralytics import YOLO

def main():
    print('\n' + '=' * 70)
    print('  🚀 TRAINING WITH COMBINED DATASET')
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
    BASE_MODEL = 'yolo11n.pt'
    DATASET_YAML = 'datasets/Combined_Drone_Faces/data.yaml'
    EPOCHS = 100
    PROJECT = 'results/combined_training'
    NAME = 'exp1_combined'
    
    print(f'\n📋 Configuration:')
    print(f'   Base: YOLO11n (pretrained)')
    print(f'   Dataset: Combined (AreoFace + Real_world)')
    print(f'   Train: 2,084 images')
    print(f'   Valid: 446 images')
    print(f'   Test: 448 images')
    print(f'   Total: 2,978 images (3x more!)')
    print(f'   Epochs: {EPOCHS}')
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
                return
        except:
            pass
    
    # Start Training
    print('\n' + '=' * 70)
    print('  🚀 Starting Training...')
    print('=' * 70)
    print('\n⏱️  Expected time: 50-60 minutes')
    print('📊 Expected mAP@50: 0.65-0.70')
    print('📈 Improvement: +13-22% over AreoFace alone!\n')
    
    try:
        torch.cuda.empty_cache()
        
        if should_resume:
            model = YOLO(str(last_pt))
            results = model.train(resume=True)
        else:
            model = YOLO(BASE_MODEL)
            
            results = model.train(
                data=DATASET_YAML,
                epochs=EPOCHS,
                imgsz=640,
                batch=SAFE_BATCH,
                device=0,
                optimizer='AdamW',
                lr0=0.001,
                lrf=0.01,
                freeze=0,
                warmup_epochs=3,
                patience=20,
                save_period=10,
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
            
            # Compare with AreoFace alone
            areoface_map50 = 0.5754
            improvement = ((map50 - areoface_map50) / areoface_map50) * 100
            
            print(f'\n📈 vs AreoFace Alone:')
            print(f'   AreoFace (1K):     {areoface_map50:.4f}')
            print(f'   Combined (3K):     {map50:.4f}')
            print(f'   Improvement:       {improvement:+.2f}%')
            
            if map50 > 0.65:
                print('\n🎉 EXCELLENT! Target achieved!')
            elif map50 > 0.60:
                print('\n✅ GOOD! Significant improvement!')
            else:
                print('\n⚠️  Lower than expected.')
            
            # Compare with base Exp3_CBAM
            base_map50 = 0.6633
            vs_base = ((map50 - base_map50) / base_map50) * 100
            
            print(f'\n📊 vs Base Model (Exp3_CBAM):')
            print(f'   Base (WIDER 16K):  {base_map50:.4f}')
            print(f'   Combined (3K):     {map50:.4f}')
            print(f'   Difference:        {vs_base:+.2f}%')
            
        except Exception as e:
            print(f'\n⚠️  Could not extract metrics: {e}')
        
        print(f'\n📁 Model saved: {run_dir}/weights/best.pt')
        print('=' * 70)
        
        torch.cuda.empty_cache()
        
    except KeyboardInterrupt:
        print('\n\n⚠️  Training interrupted!')
        print('   Run again to resume.')
        
    except RuntimeError as ex:
        err = str(ex)
        torch.cuda.empty_cache()
        
        print('\n' + '=' * 70)
        print('  ❌ ERROR')
        print('=' * 70)
        
        if 'CUDA out of memory' in err:
            print(f'\nGPU out of memory!')
            print(f'Solution: Reduce batch size to {SAFE_BATCH//2}')
        elif 'cuDNN' in err:
            print(f'\ncuDNN error!')
            print(f'Solution: Run again')
        else:
            print(f'\nError: {ex}')
        
        sys.exit(1)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\n\n⚠️  Interrupted')
        sys.exit(0)
