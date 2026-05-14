# ⚡ Quick Reference Card

## 🔄 Training Resume করতে

### সমস্যা: Training আটকে গেছে
```bash
# Step 1: Fix করুন
cd "/home/cse/Music/Sujan Yolo Reseach/Learn/Drone_Face_Research"
python3 fix_resume.py

# Step 2: Verify করুন
python3 -c "import torch; ckpt=torch.load('runs/detect/results/ablation/Exp3_CBAM/weights/last.pt', map_location='cpu'); print(f'Epoch: {ckpt[\"epoch\"]}')"

# Step 3: Resume করুন
# Jupyter: Kernel → Restart → Run All
```

---

## 📊 Status Check করতে

```bash
# সব experiments
cat runs/detect/results/ablation/*/state.json

# Specific experiment
cat runs/detect/results/ablation/Exp3_CBAM/state.json

# Checkpoints দেখতে
ls -lht runs/detect/results/ablation/Exp3_CBAM/weights/
```

---

## 🛠️ Manual Fix করতে

```bash
# Step 1: Latest checkpoint খুঁজুন
ls -lht runs/detect/results/ablation/Exp3_CBAM/weights/

# Step 2: Copy করুন (ধরুন epoch45 latest)
cp runs/detect/results/ablation/Exp3_CBAM/weights/epoch45.pt \
   runs/detect/results/ablation/Exp3_CBAM/weights/last.pt

# Step 3: Verify করুন
python3 -c "import torch; print(torch.load('runs/detect/results/ablation/Exp3_CBAM/weights/last.pt', map_location='cpu')['epoch'])"
```

---

## 🎯 Remember

**দুইটাই লাগবে:**
1. ✅ `last.pt` — Actual model weights
2. ✅ `state.json` — Metadata tracking

**শুধু `state.json` edit করলে কাজ হবে না!**

---

## 📁 Important Files

| File | Purpose |
|------|---------|
| `fix_resume.py` | Automatic fix script |
| `train_ablation_v3.ipynb` | Smart notebook |
| `TRAINING_STATUS.md` | Progress tracking |
| `archive/AI_TECHNIQUE_TRAINING_RESUME.md` | Full documentation |

---

## 🆘 Emergency Commands

```bash
# GPU check
nvidia-smi

# Kill stuck process
pkill -f python

# Clear GPU memory
python3 -c "import torch; torch.cuda.empty_cache()"

# Restart Jupyter kernel
# Kernel → Restart Kernel
```
