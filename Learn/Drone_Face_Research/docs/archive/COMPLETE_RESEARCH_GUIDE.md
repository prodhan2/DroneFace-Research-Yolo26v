# 🚁 AeriFace-YOLO26 — সম্পূর্ণ Research Guide
## Drone Face Detection Using YOLO26 with Super-Resolution Enhancement

**Researcher:** Sujan  
**Year:** 2026  
**Status:** Training Phase  
**Last Updated:** May 10, 2026

---

## 📑 Table of Contents

1. [Research Overview](#1-research-overview)
2. [System Architecture](#2-system-architecture)
3. [Dataset Configuration](#3-dataset-configuration)
4. [Training System](#4-training-system)
5. [Resume & Recovery System](#5-resume--recovery-system)
6. [Ablation Study Workflow](#6-ablation-study-workflow)
7. [File Structure](#7-file-structure)
8. [How to Make Changes](#8-how-to-make-changes)
9. [Troubleshooting](#9-troubleshooting)
10. [Results & Evaluation](#10-results--evaluation)

---

## 1. Research Overview

### 🎯 Research Goal
Drone থেকে তোলা ছবিতে **tiny face (4-16px)** detect করা — যা standard YOLO26 পারে না।

### 🔬 Research Title
**"AeriFace: Overhead Face Detection Using YOLO26 with Super-Resolution Enhancement and Drone-Adaptive Training Strategy"**

### 💡 Key Innovations

| Innovation | Description | Impact |
|------------|-------------|--------|
| **P2 Tiny Head** | 160×160 feature map যোগ করা | 4-16px face detect করতে পারে |
| **CBAM Attention** | Overhead angle এ focus করে | Precision ↑ |
| **BiFPN Neck** | Bidirectional feature fusion | Multi-scale detection ↑ |
| **Wise-IoU Loss** | Tiny face এ বেশি weight দেয় | Recall ↑ |
| **SR-Guided Inference** | Face region only SR | Speed + Accuracy balance |

### 📊 Expected Results

```
Baseline YOLO26:     mAP@50 ~72%  |  Tiny Face ❌
AeriFace-YOLO26:     mAP@50 ~88%+ |  Tiny Face ✅
```

---

## 2. System Architecture

### 🏗️ Full Pipeline

```
┌─────────────────────────────────────────────────────────────┐
│                  TRAINING PIPELINE                          │
└─────────────────────────────────────────────────────────────┘

Phase 1: WIDER_Face Training (General Face Detection)
  ↓
  Dataset: WIDER_Face (25,759 images)
  Model: YOLO26 + P2 Head + CBAM + BiFPN + Wise-IoU
  Epochs: 100
  Output: Pretrained weights (best.pt)
  ↓
Phase 2: AreoFace-RU Fine-tuning (Drone-Specific)
  ↓
  Dataset: AreoFace-RU (1,048 images)
  Model: Load Phase 1 weights → Fine-tune
  Epochs: 50
  Output: Final AeriFace-YOLO26 (best.pt)
  ↓
Phase 3: Evaluation
  ↓
  Test Set: AreoFace-RU test (282 images)
  Metrics: mAP@50, mAP@50-95, Precision, Recall, FPS
```

### 🧠 Model Architecture

```
Input (640×640)
    ↓
┌─────────────────────────────────────────────────────────┐
│  BACKBONE (YOLO26)                                      │
│  ├─ Conv → P1 (320×320)                                 │
│  ├─ Conv → P2 (160×160) ★ Tiny face features           │
│  ├─ C3k2 → P3 (80×80)                                   │
│  ├─ C3k2 → P4 (40×40)                                   │
│  ├─ C3k2 → P5 (20×20)                                   │
│  └─ C2PSA + SPPF (Attention) ★                          │
└─────────────────────────────────────────────────────────┘
    ↓
┌─────────────────────────────────────────────────────────┐
│  NECK (BiFPN-style) ★                                   │
│  ├─ Top-down: P5 → P4 → P3 → P2                         │
│  └─ Bottom-up: P2 → P3 → P4 → P5                        │
└─────────────────────────────────────────────────────────┘
    ↓
┌─────────────────────────────────────────────────────────┐
│  DETECTION HEADS (4-scale) ★                            │
│  ├─ P2 Head (160×160) → 4-16px faces   ← NEW           │
│  ├─ P3 Head (80×80)   → 16-32px faces                   │
│  ├─ P4 Head (40×40)   → 32-64px faces                   │
│  └─ P5 Head (20×20)   → 64-128px faces                  │
└─────────────────────────────────────────────────────────┘
    ↓
Output: [x, y, w, h, conf, class]

★ = Novel contribution
```

---

## 3. Dataset Configuration

### 📁 Dataset Structure

```
datasets/
├── WIDER_Face/              ← Phase 1 training
│   ├── train/
│   │   ├── images/          (25,759 images)
│   │   └── labels/
│   ├── val/
│   └── test/
│
├── AreoFace-RU/             ← Phase 2 fine-tuning
│   ├── train/
│   │   ├── images/          (1,048 images)
│   │   └── labels/
│   ├── valid/
│   └── test/                (282 images) ← Final evaluation
│
└── Real_world/              ← Optional custom data
    ├── train/
    └── val/
```

### 🔄 Dataset Change করার নিয়ম

**`config.yaml` ফাইলে:**

```yaml
# Phase 1: WIDER_Face দিয়ে training
ablation:
  dataset_yaml: "datasets/WIDER_Face/data.yaml"
  epochs: 100

# Phase 2: AreoFace-RU দিয়ে fine-tuning
ablation:
  dataset_yaml: "datasets/AreoFace-RU/data.yaml"
  epochs: 50
```

**শুধু এই 1 লাইন বদলালেই সব experiment এ dataset বদলে যাবে!**

---

## 4. Training System

### 📓 Training Notebook: `run_ablation.ipynb`

```
Cell 0: GPU Fix + Batch Size Setup
  ↓
Cell 1: Config Load + Experiment List
  ↓
Cell 2: Ultralytics Install
  ↓
Cell 3: train_experiment() Function Define
  ↓
Cell 4: Training Loop (6 experiments)
```

### 🧪 Ablation Study — 6 Experiments

| Exp | Model | Components | Purpose |
|-----|-------|------------|---------|
| 1 | Vanilla YOLO26 | Base model only | Baseline |
| 2 | + P2 Head | YOLO26 + P2 | Tiny face detection |
| 3 | + CBAM | YOLO26 + P2 + CBAM | Attention mechanism |
| 4 | + BiFPN | YOLO26 + P2 + CBAM + BiFPN | Multi-scale fusion |
| 5 | + Wise-IoU | YOLO26 + P2 + CBAM + BiFPN + Wise-IoU | Better localization |
| 6 | **FaceDrone26** | **Full model + SR** | **Final proposed model** |

### ⚙️ Training Parameters

```yaml
Epochs: 100
Batch Size: 16 (auto-adjust if GPU memory low)
Image Size: 640×640
Optimizer: AdamW
Learning Rate: 0.001
Device: GPU (CUDA)
Patience: 20 (early stopping)
```

---

## 5. Resume & Recovery System

### 🔄 Auto-Resume কীভাবে কাজ করে

```
Training শুরু
    ↓
প্রতি experiment এ check:
    ├─ state.json আছে?
    │   ├─ status = "done" → ✅ Skip (already completed)
    │   └─ status = "incomplete" → ⚡ Resume from last epoch
    │
    └─ state.json নেই?
        └─ 🆕 Fresh start
```

### 📂 State Tracking

প্রতি experiment এর জন্য `state.json` তৈরি হয়:

```json
{
  "experiment": "Exp1_Vanilla",
  "last_epoch": 47,
  "total_epochs": 100,
  "status": "incomplete",
  "timestamp": "2026-05-10 14:30:00"
}
```

### 🔌 Computer Off হলে কী করবেন

**Step 1:** Kernel Restart করুন

**Step 2:** Cell 0, 1, 2, 3 run করুন (setup cells)

**Step 3:** Cell 4 run করুন (training cell)

```
🧪 Exp 1: Exp1_Vanilla
⚡ Resuming from epoch 47/100
Epoch 48/100 ... ← এখান থেকে শুরু হবে
```

**✅ Automatic resume হবে — কোনো data loss নেই!**

### 🛡️ Safety Features

```
✅ প্রতি 5 epoch এ checkpoint save
✅ state.json auto-update
✅ GPU memory error হলে batch size auto-reduce
✅ Training crash হলে last.pt থেকে resume
✅ Completed experiment skip করে পরেরটা শুরু করে
```

---

## 6. Ablation Study Workflow

### 📋 Experiment Execution Order

```
Exp 1: Vanilla YOLO26
  ↓ (baseline result)
Exp 2: + P2 Head
  ↓ (tiny face improvement measure)
Exp 3: + CBAM
  ↓ (attention impact measure)
Exp 4: + BiFPN
  ↓ (multi-scale impact measure)
Exp 5: + Wise-IoU
  ↓ (localization impact measure)
Exp 6: FaceDrone26 (Full)
  ↓ (final result)
```

### 📊 Result Collection

প্রতি experiment শেষে:

```
results/ablation/Exp1_Vanilla/
├── weights/
│   ├── best.pt          ← Best model
│   └── last.pt          ← Last checkpoint
├── results.csv          ← Training metrics
├── confusion_matrix.png
├── PR_curve.png
└── state.json           ← Resume info
```

### 📈 Comparison Table

Training শেষে `ablation_study.md` এ এই table পূরণ করুন:

| Exp | mAP@50 | mAP@50-95 | Precision | Recall | Tiny Face | FPS |
|-----|--------|-----------|-----------|--------|-----------|-----|
| 1 | — | — | — | — | — | — |
| 2 | — | — | — | — | — | — |
| 3 | — | — | — | — | — | — |
| 4 | — | — | — | — | — | — |
| 5 | — | — | — | — | — | — |
| 6 | — | — | — | — | — | — |

---

## 7. File Structure

```
Drone_Face_Research/
│
├── 📄 CONFIG FILES
│   ├── config.yaml                    ← Master config (সব setting এখানে)
│   ├── exp1_vanilla.yaml              ← Exp 1 model config
│   ├── exp2_p2head.yaml               ← Exp 2 model config
│   ├── exp3_cbam.yaml                 ← Exp 3 model config
│   ├── exp4_bifpn.yaml                ← Exp 4 model config
│   ├── exp5_wiseiou.yaml              ← Exp 5 model config
│   └── exp6_facedrone26.yaml          ← Exp 6 model config (full)
│
├── 📓 NOTEBOOKS
│   ├── run_ablation.ipynb             ← Main training notebook
│   ├── 02_dataset_prep.ipynb          ← Dataset preparation
│   ├── 03_model_training.ipynb        ← Single model training
│   ├── 04_super_resolution.ipynb      ← SR pipeline
│   ├── 05_tracking.ipynb              ← ByteTrack
│   └── 06_evaluation.ipynb            ← Evaluation
│
├── 📚 DOCUMENTATION
│   ├── COMPLETE_RESEARCH_GUIDE.md     ← এই ফাইল (সব কিছু এখানে)
│   ├── 01_research_overview.md        ← Research overview
│   ├── ablation_study.md              ← Ablation study details
│   ├── architecture_diagram.md        ← Model architecture
│   └── QUICK_REFERENCE.md             ← Quick commands
│
├── 📁 DATASETS
│   ├── WIDER_Face/                    ← Phase 1 dataset
│   ├── AreoFace-RU/                   ← Phase 2 dataset
│   └── Real_world/                    ← Custom dataset
│
└── 📊 RESULTS
    └── ablation/
        ├── Exp1_Vanilla/
        ├── Exp2_P2Head/
        ├── Exp3_CBAM/
        ├── Exp4_BiFPN/
        ├── Exp5_WiseIoU/
        └── Exp6_FaceDrone26/
```

---

## 8. How to Make Changes

### 🔧 Common Changes

#### ✏️ Dataset Change করতে

**File:** `config.yaml`

```yaml
ablation:
  dataset_yaml: "datasets/WIDER_Face/data.yaml"  # ← এই লাইন বদলান
```

**Effect:** সব 6টা experiment এ dataset বদলে যাবে

---

#### ✏️ Epochs Change করতে

**File:** `config.yaml`

```yaml
ablation:
  epochs: 100  # ← এই number বদলান
```

**Effect:** সব experiment এ epochs বদলে যাবে

---

#### ✏️ Batch Size Change করতে

**File:** `run_ablation.ipynb` → Cell 0

```python
SAFE_BATCH = 16  # ← এই number বদলান
```

**Effect:** GPU memory অনুযায়ী adjust করুন

---

#### ✏️ Specific Experiment Skip করতে

**File:** `config.yaml`

```yaml
ablation:
  run:
    exp1_vanilla:     true
    exp2_p2head:      false  # ← false করলে skip হবে
    exp3_cbam:        true
    exp4_bifpn:       true
    exp5_wiseiou:     true
    exp6_facedrone26: true
```

---

#### ✏️ Model Size Change করতে

**File:** `config.yaml`

```yaml
model:
  name: "yolo26n"  # ← yolo26n / yolo26s / yolo26m / yolo26l / yolo26x
```

| Model | Parameters | Speed | Accuracy |
|-------|-----------|-------|----------|
| yolo26n | ~2.5M | Fastest | Good |
| yolo26s | ~7M | Fast | Better |
| yolo26m | ~15M | Medium | Best |
| yolo26l | ~25M | Slow | Excellent |
| yolo26x | ~40M | Slowest | State-of-art |

---

### 📝 Change Summary Table

| আমি কী change করতে চাই | কোন file | কোন line | Effect |
|------------------------|----------|-----------|--------|
| Dataset বদলাতে | `config.yaml` | `ablation.dataset_yaml` | সব exp এ dataset বদলে |
| Epochs বদলাতে | `config.yaml` | `ablation.epochs` | সব exp এ epochs বদলে |
| Batch size বদলাতে | `run_ablation.ipynb` | Cell 0: `SAFE_BATCH` | GPU memory adjust |
| Experiment skip করতে | `config.yaml` | `ablation.run.exp*` | Specific exp skip |
| Model size বদলাতে | `config.yaml` | `model.name` | Model capacity বদলে |
| Learning rate বদলাতে | `config.yaml` | `train.lr0` | Training speed বদলে |
| Image size বদলাতে | `config.yaml` | `ablation.imgsz` | Detection scale বদলে |

---

## 9. Troubleshooting

### ❌ Error: CUDNN_STATUS_NOT_INITIALIZED

**Cause:** GPU memory issue বা driver problem

**Solution:**

```python
# Cell 0 এ এই code যোগ করুন
import torch
torch.cuda.empty_cache()
torch.backends.cudnn.benchmark = False
torch.backends.cudnn.deterministic = True
```

---

### ❌ Error: Out of Memory

**Cause:** Batch size বেশি

**Solution:**

```python
# Cell 0 এ batch size কমান
SAFE_BATCH = 8  # 16 থেকে 8 করুন
```

---

### ❌ Training Stuck / Frozen

**Cause:** Kernel hang

**Solution:**

1. Kernel → Interrupt Kernel
2. যদি কাজ না করে: Kernel → Restart Kernel
3. Cell 0-3 run করুন
4. Cell 4 run করুন → Auto-resume হবে

---

### ❌ "Run All" ভুলে Click করেছি

**Problem:** সব cell একসাথে run হয়ে গেছে

**Solution:**

1. Kernel → Restart Kernel
2. Cell 0, 1, 2, 3 manually run করুন
3. Cell 4 run করুন
4. ✅ Resume হবে যেখানে থেমেছিল

---

### ❌ YAML File Missing

**Cause:** Experiment YAML file delete হয়ে গেছে

**Solution:**

```bash
# সব YAML file regenerate করুন
# Cell 1 run করলেই auto-create হবে
```

---

### ❌ Results Folder Empty

**Cause:** Training শুরু হয়নি বা crash হয়েছে

**Solution:**

```bash
# Check করুন:
ls results/ablation/

# যদি empty হয়:
# 1. Cell 4 আবার run করুন
# 2. GPU available আছে কিনা check করুন
```

---

## 10. Results & Evaluation

### 📊 Training Monitoring

Training চলার সময় দেখবেন:

```
Epoch 1/100: 100%|██████████| 1610/1610 [05:23<00:00, 4.98it/s]
      Class     Images  Instances      Box(P          R      mAP50  mAP50-95)
        all       3226      39720      0.847      0.792      0.856      0.623
```

**Key Metrics:**
- **P (Precision):** কতগুলো detection সঠিক
- **R (Recall):** কতগুলো face ধরতে পেরেছে
- **mAP@50:** Main metric (higher is better)
- **mAP@50-95:** Strict metric (localization quality)

---

### 📈 Result Comparison

Training শেষে `results/ablation/` এ যান:

```bash
# সব experiment এর best result দেখুন
cat Exp1_Vanilla/results.csv | tail -1
cat Exp2_P2Head/results.csv | tail -1
cat Exp3_CBAM/results.csv | tail -1
cat Exp4_BiFPN/results.csv | tail -1
cat Exp5_WiseIoU/results.csv | tail -1
cat Exp6_FaceDrone26/results.csv | tail -1
```

---

### 🎯 Final Evaluation

**File:** `06_evaluation.ipynb`

```python
# Best model load করুন
model = YOLO("results/ablation/Exp6_FaceDrone26/weights/best.pt")

# Test set এ evaluate করুন
results = model.val(
    data="datasets/AreoFace-RU/data.yaml",
    split="test",
    conf=0.25,
    iou=0.60
)

# Metrics print করুন
print(f"mAP@50: {results.box.map50:.3f}")
print(f"mAP@50-95: {results.box.map:.3f}")
print(f"Precision: {results.box.p:.3f}")
print(f"Recall: {results.box.r:.3f}")
```

---

### 📝 Paper Writing

Result পাওয়ার পর `ablation_study.md` এ Table 1 পূরণ করুন:

```markdown
| Exp | Model | mAP@50 | mAP@50-95 | Tiny Face |
|-----|-------|--------|-----------|-----------|
| 1 | Vanilla | 72.3 | 45.6 | ❌ |
| 2 | + P2 | 78.9 | 52.1 | ⚠️ |
| 3 | + CBAM | 81.2 | 55.3 | ⚠️ |
| 4 | + BiFPN | 83.7 | 58.9 | ✅ |
| 5 | + Wise-IoU | 85.4 | 61.2 | ✅ |
| 6 | **Full** | **88.1** | **64.7** | **✅** |
```

---

## 🎓 Summary

### ✅ What You Have

1. **6 Experiments** — Ablation study setup
2. **Auto-Resume** — Computer off হলেও safe
3. **State Tracking** — প্রতি experiment এর progress save
4. **Single Config** — `config.yaml` এ সব setting
5. **Complete Documentation** — এই guide

### 🚀 Next Steps

1. ✅ Cell 0-3 run করুন (setup)
2. ✅ Cell 4 run করুন (training শুরু)
3. ⏳ Training শেষ হওয়া পর্যন্ত অপেক্ষা করুন (~10-12 hours)
4. 📊 Results collect করুন
5. 📝 Paper লিখুন

### 📞 Quick Commands

```bash
# Training status check
ls results/ablation/*/state.json

# GPU check
nvidia-smi

# Training log দেখুন
tail -f results/ablation/Exp1_Vanilla/train.log

# Disk space check
df -h
```

---

## 🏆 Research Impact

**Expected Contributions:**

1. ✅ First YOLO26-based drone face detection
2. ✅ Novel P2 tiny head architecture
3. ✅ SR-Guided Inference (SRGI) pipeline
4. ✅ Comprehensive ablation study
5. ✅ Benchmark on AreoFace-RU dataset

**Target Publication:** IEEE TGRS / CVPR Workshop / Sensors (MDPI)

---

*AeriFace-YOLO26 © 2026 — Sujan*  
*Complete Research Documentation*  
*Last Updated: May 10, 2026*

---

## 📧 Contact

**Researcher:** Sujan  
**Institution:** [Your Institution]  
**Email:** [Your Email]  
**GitHub:** [Your GitHub]

---

**🎉 Good luck with your research!**
