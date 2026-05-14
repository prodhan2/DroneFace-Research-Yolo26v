# 📊 FaceDrone26 Training Status

**Last Updated:** 2026-05-12 18:15

---

## 🎯 Overall Progress

```
████████████░░░░░░░░░░░░░░░░░░░░ 33% Complete (2/6 experiments)
```

| # | Experiment | Status | Epochs | mAP@50 | mAP@50-95 | Precision | Recall |
|---|------------|--------|--------|--------|-----------|-----------|--------|
| 1 | Exp1_Vanilla | ✅ DONE | 100/100 | 0.6285 | 0.3238 | 0.8193 | 0.5628 |
| 2 | Exp2_P2Head | ✅ DONE | 100/100 | 0.6671 | 0.3581 | 0.8393 | 0.5893 |
| 3 | **Exp3_CBAM** | **⚡ RESUME** | **45/100** | **TBD** | **TBD** | **TBD** | **TBD** |
| 4 | Exp4_BiFPN | ⏳ PENDING | 0/100 | - | - | - | - |
| 5 | Exp5_WiseIoU | ⏳ PENDING | 0/100 | - | - | - | - |
| 6 | Exp6_FaceDrone26 | ⏳ PENDING | 0/100 | - | - | - | - |

---

## 🔥 Current Task

### Exp3_CBAM — Resume Training

**Architecture:** YOLO26 + P2 Head + CBAM Attention

**Status:**
- ✅ Checkpoint restored: `epoch45.pt → last.pt`
- ✅ State updated: `last_epoch = 45`
- ✅ Ready to resume

**Remaining:**
- 55 epochs to complete
- Estimated time: ~2-3 hours (GTX 1070)

**Next Steps:**
1. Kernel → Restart Kernel
2. Open: `train_ablation_v2.ipynb` or `train_ablation_v3.ipynb`
3. Click: Run All

---

## 📈 Progress Comparison

### mAP@50 Improvement

```
Exp1_Vanilla:  0.6285  ████████████████████████████░░░░░░░░░░░░░░░░░░░░
Exp2_P2Head:   0.6671  ██████████████████████████████████░░░░░░░░░░░░░░ (+6.1%)
Exp3_CBAM:     TBD     ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
```

**Expected:** Exp3_CBAM should improve further with attention mechanism

---

## 🛠️ Technical Details

### Dataset
- **Name:** WIDER Face
- **Train Images:** 12,880
- **Val Images:** 3,226
- **Classes:** 1 (face)

### Training Config
- **Epochs:** 100
- **Batch Size:** 6 (auto-adjusted for GTX 1070 8GB)
- **Image Size:** 640x640
- **Optimizer:** AdamW
- **Learning Rate:** 0.001 → 0.01 (cosine decay)
- **Augmentation:** Mosaic, Mixup, HSV, Flip

### Hardware
- **GPU:** NVIDIA GeForce GTX 1070
- **VRAM:** 8 GB
- **Batch Size:** 6 (safe for 8GB)

---

## 📁 File Structure

```
runs/detect/results/ablation/
├── Exp1_Vanilla/
│   ├── weights/
│   │   ├── best.pt      ✅ (mAP@50: 0.6285)
│   │   └── last.pt
│   └── state.json       ✅ (status: done)
│
├── Exp2_P2Head/
│   ├── weights/
│   │   ├── best.pt      ✅ (mAP@50: 0.6671)
│   │   └── last.pt
│   └── state.json       ✅ (status: done)
│
├── Exp3_CBAM/
│   ├── weights/
│   │   ├── best.pt      ⚡ (epoch 45)
│   │   ├── last.pt      ⚡ (epoch 45) ← RESTORED
│   │   ├── epoch45.pt   ✅
│   │   ├── epoch40.pt   ✅
│   │   └── ...
│   └── state.json       ⚡ (status: running, epoch: 45)
│
└── [Exp4-6 pending...]
```

---

## 🚨 Recent Issue & Fix

### Problem
- Accidentally clicked "Run All" while training was in progress
- Training restarted from epoch 1 instead of resuming from epoch 45

### Solution Applied
1. ✅ Restored `epoch45.pt → last.pt`
2. ✅ Updated `state.json` with correct epoch
3. ✅ Created `train_ablation_v3.ipynb` with smart resume logic
4. ✅ Created `fix_resume.py` for future issues

### Prevention
- Use `train_ablation_v3.ipynb` (smart checkpoint detection)
- Automatic resume from latest epoch
- Crash-safe training

---

## 📝 Notes

### Completed Experiments

**Exp1_Vanilla (Baseline)**
- Pure YOLO26n architecture
- No modifications
- Baseline performance: mAP@50 = 0.6285

**Exp2_P2Head (+ High Resolution)**
- Added P2 detection head for small faces
- Improvement: +6.1% mAP@50
- Better recall: 0.5628 → 0.5893

### In Progress

**Exp3_CBAM (+ Attention)**
- Adding CBAM attention mechanism
- Expected: Better feature selection
- Target: >0.68 mAP@50

### Upcoming

**Exp4_BiFPN (+ Better FPN)**
- Bidirectional Feature Pyramid Network
- Expected: Better multi-scale fusion

**Exp5_WiseIoU (+ Better Loss)**
- Wise-IoU loss function
- Expected: Better bounding box regression

**Exp6_FaceDrone26 (Full Model)**
- All improvements combined
- Target: >0.75 mAP@50

---

## 🎯 Research Goals

### Ablation Study Objectives
1. ✅ Establish baseline (Vanilla YOLO26)
2. ✅ Test P2 head impact
3. ⚡ Test CBAM attention impact (in progress)
4. ⏳ Test BiFPN impact
5. ⏳ Test Wise-IoU impact
6. ⏳ Test full model (FaceDrone26)

### Expected Outcomes
- Incremental improvement at each step
- Identify which component contributes most
- Final model should outperform baseline by >15%

---

## 🔄 Quick Commands

### Check Status
```bash
# All experiments
cat runs/detect/results/ablation/*/state.json

# Current experiment
cat runs/detect/results/ablation/Exp3_CBAM/state.json
```

### Fix Resume (if needed)
```bash
cd "/home/cse/Music/Sujan Yolo Reseach/Learn/Drone_Face_Research"
python3 fix_resume.py
```

### Monitor Training
```bash
# Watch GPU usage
watch -n 1 nvidia-smi

# Check latest checkpoint
ls -lht runs/detect/results/ablation/Exp3_CBAM/weights/ | head
```

---

## 📞 Support Files

- `QUICK_FIX.md` — Quick reference for resume issue
- `RESUME_GUIDE.md` — Detailed guide on training resume
- `fix_resume.py` — Automatic checkpoint restoration script
- `train_ablation_v3.ipynb` — Improved notebook with smart resume

---

**Status:** ✅ Ready to continue training from epoch 45
**Action Required:** Restart kernel and run notebook
