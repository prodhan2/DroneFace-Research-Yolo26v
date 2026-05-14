#!/usr/bin/env python3
"""
Fix Exp3_CBAM state.json to resume from correct epoch
"""

import json
import torch
from pathlib import Path

# Paths
exp3_dir = Path("runs/detect/results/ablation/Exp3_CBAM")
state_file = exp3_dir / "state.json"
last_ckpt = exp3_dir / "weights" / "last.pt"

print("=" * 60)
print("  🔧 Fixing Exp3_CBAM Resume State")
print("=" * 60)

# Check last.pt
if last_ckpt.exists():
    ckpt = torch.load(str(last_ckpt), map_location='cpu')
    actual_epoch = ckpt.get('epoch', -1)
    best_fitness = ckpt.get('best_fitness', 0)
    
    print(f"  Last checkpoint: {last_ckpt.name}")
    print(f"  Actual epoch: {actual_epoch}")
    print(f"  Best fitness: {best_fitness:.4f}")
    
    # Update state.json
    if state_file.exists():
        state = json.loads(state_file.read_text())
    else:
        state = {}
    
    state.update({
        'status': 'running',
        'exp_id': 3,
        'exp_name': 'Exp3_CBAM',
        'last_epoch': actual_epoch,
        'total_epochs': 100,
        'dataset': 'datasets/wider_face.yaml',
        'best_fitness': round(best_fitness, 4),
    })
    
    state_file.write_text(json.dumps(state, indent=2))
    
    print(f"  ✅ Updated state.json")
    print(f"  Status: {state['status']}")
    print(f"  Last epoch: {state['last_epoch']}")
    print(f"  Remaining: {100 - actual_epoch} epochs")
    print("=" * 60)
    print()
    print("✅ Now you can run the notebook again!")
    print("   It will resume from epoch", actual_epoch)
else:
    print("  ❌ No checkpoint found!")
    print("=" * 60)
