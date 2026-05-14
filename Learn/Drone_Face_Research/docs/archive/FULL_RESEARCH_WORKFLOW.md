# 🚁 AeriFace-YOLO26 — সম্পূর্ণ Research Workflow Guide
## আপনার Research কীভাবে কাজ করছে — A to Z সব কিছু

**Researcher:** Sujan  
**Research Title:** AeriFace: Overhead Face Detection Using YOLO26 with Super-Resolution Enhancement  
**Year:** 2026  
**Last Updated:** May 10, 2026

---

## 📑 Table of Contents

1. [Research Overview — কী করছেন](#1-research-overview)
2. [System Architecture — কীভাবে কাজ করে](#2-system-architecture)
3. [File Structure — কোথায় কী আছে](#3-file-structure)
4. [Training Workflow — Training কীভাবে চলে](#4-training-workflow)
5. [Configuration System — Setting কোথায় বদলাবেন](#5-configuration-system)
6. [Resume & Recovery — Computer Off হলে কী হবে](#6-resume--recovery)
7. [Dataset Management — Dataset কীভাবে বদলাবেন](#7-dataset-management)
8. [Ablation Study — 6টা Experiment কী](#8-ablation-study)
9. [Results & Evaluation — Result কীভাবে দেখবেন](#9-results--evaluation)
10. [Troubleshooting — Error হলে কী করবেন](#10-troubleshooting)
11. [Quick Reference — Common Commands](#11-quick-reference)

---

## 1. Research Overview

### 🎯 আপনি কী করছেন?

**Problem:** Drone থেকে তোলা ছবিতে মানুষের মুখ detect করা — বিশেষত **tiny face (4-16px)** যা standard YOLO26 পারে না।

**Solution:** YOLO26 এ নতুন component যোগ করে একটা custom model তৈরি করছেন — **AeriFace-YOLO26**

**Research Title:**  
> "AeriFace: Overhead Face Detection Using YOLO26 with Super-Resolution Enhancement and Drone-Adaptive Training Strategy"

### 💡 আপনার Contribution

| Innovation | কী করে | Impact |
|------------|---------|--------|
| **P2 Tiny Head** | 160×160 feature map যোগ করা | 4-16px face detect করতে পারে |
| **CBAM Attention** | Overhead angle এ focus করে | Precision বাড়ে |
| **BiFPN Neck** | Multi-scale feature fusion | Small object detection ভালো হয় |
| **Wise-IoU Loss** | Tiny face এ বেশি weight দেয় | Recall বাড়ে |
| **SR-Guided Inference** | Face region only SR | Speed + Accuracy balance |

### 📊 Expected Result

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
  │
  ├─ Dataset: WIDER_Face (25,759 images)
  ├─ Model: YOLO26 + P2 Head + CBAM + BiFPN + Wise-IoU
  ├─ Epochs: 100
  └─ Output: Pretrained weights (best.pt)
  
Phase 2: AreoFace-RU Fine-tuning (Drone-Specific)
  │
  ├─ Dataset: AreoFace-RU (1,048 images)
  ├─ Model: Load Phase 1 weights → Fine-tune
  ├─ Epochs: 50
  └─ Output: Final AeriFace-YOLO26 (best.pt)
  
Phase 3: Evaluation
  │
  ├─ Test Set: AreoFace-RU test (282 images)
  └─ Metrics: mAP@50, mAP@50-95, Precision, Recall, FPS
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

★ = আপনার contribution
```

---

## 3. File Structure

### 📁 আপনার Project এ কী কী আছে

```
Drone_Face_Research/
│
├── 📄 CONFIG FILES (Settings)
│   ├── config.yaml                    ← Master config (সব setting এখানে)
│   ├── exp1_vanilla.yaml              ← Exp 1 model config
│   ├── exp2_p2head.yaml               ← Exp 2 model config
│   ├── exp3_cbam.yaml                 ← Exp 3 model config
│   ├── exp4_bifpn.yaml                ← Exp 4 model config
│   ├── exp5_wiseiou.yaml              ← Exp 5 model config
│   └── exp6_facedrone26.yaml          ← Exp 6 model config (full)
│
├── 📓 NOTEBOOKS (Code)
│   ├── run_ablation.ipynb             ← Main training notebook ★
│   ├── prepare_dataset.ipynb          ← Dataset preparation
│   ├── 02_dataset_prep.ipynb
│   ├── 03_model_training.ipynb
│   ├── 04_super_resolution.ipynb
│   ├── 05_tracking.ipynb
│   └── 06_evaluation.ipynb
│
├── 📚 DOCUMENTATION (Guides)
│   ├── FULL_RESEARCH_WORKFLOW.md      ← এই ফাইল (সব কিছু এখানে)
│   ├── COMPLETE_RESEARCH_GUIDE.md     ← Complete guide
│   ├── ablation_study.md              ← Ablation study details
│   ├── architecture_diagram.md        ← Model architecture
│   ├── RESUME_WORKFLOW.md             ← Resume system
│   └── QUICK_REFERENCE.md             ← Quick commands
│
├── 📁 DATASETS (Training Data)
│   ├── WIDER_Face/                    ← Phase 1 dataset
│   │   ├── train/ (25,759 images)
│   │   ├── val/
│   │   └── test/
│   │
│   ├── AreoFace-RU/                   ← Phase 2 dataset
│   │   ├── train/ (1,048 images)
│   │   ├── valid/
│   │   └── test/ (282 images)
│   │
│   └── Real_world/                    ← Custom dataset (optional)
│
├── 📊 RESULTS (Training Output)
│   └── ablation/
│       ├── Exp1_Vanilla/
│       │   ├── weights/
│       │   │   ├── best.pt          ← Best model
│       │   │   └── last.pt          ← Last checkpoint
│       │   ├── results.csv          ← Training metrics
│       │   ├── confusion_matrix.png
│       │   ├── PR_curve.png
│       │   └── state.json           ← Resume info ★
│       │
│       ├── Exp2_P2Head/
│       ├── Exp3_CBAM/
│       ├── Exp4_BiFPN/
│       ├── Exp5_WiseIoU/
│       └── Exp6_FaceDrone26/
│
└── 📦 MODELS (Pretrained Weights)
    └── yolo26n.pt                     ← Base YOLO26 weights
```

---

## 4. Training Workflow

### 📓 Main Training Notebook: `run_ablation.ipynb`

```
┌───────────────────────────────────────────────────────────────┐
│  Cell 0: GPU Fix + Batch Size Setup                          │
│  ────────────────────────────────────────────────────────────│
│  import torch                                                 │
│  torch.cuda.empty_cache()                                     │
│  SAFE_BATCH = 16  ← GPU memory অনুযায়ী adjust              │
└───────────────────────────────────────────────────────────────┘
    ↓
┌───────────────────────────────────────────────────────────────┐
│  Cell 1: Config Load + Experiment List                       │
│  ────────────────────────────────────────────────────────────│
│  config = load_yaml("config.yaml")                            │
│  EXPERIMENTS = [Exp1, Exp2, Exp3, Exp4, Exp5, Exp6]          │
└───────────────────────────────────────────────────────────────┘
    ↓
┌───────────────────────────────────────────────────────────────┐
│  Cell 2: Ultralytics Install                                 │
│  ────────────────────────────────────────────────────────────│
│  pip install ultralytics                                      │
└───────────────────────────────────────────────────────────────┘
    ↓
┌───────────────────────────────────────────────────────────────┐
│  Cell 3: train_experiment() Function Define                  │
│  ────────────────────────────────────────────────────────────│
│  def train_experiment(exp_name, yaml_file, ...):              │
│      # Resume logic + Training code                           │
└───────────────────────────────────────────────────────────────┘
    ↓
┌───────────────────────────────────────────────────────────────┐
│  Cell 4: Training Loop (Main Cell) ★                         │
│  ────────────────────────────────────────────────────────────│
│  for exp in EXPERIMENTS:                                      │
│      train_experiment(exp)  ← এখানে সব training হয়           │
└───────────────────────────────────────────────────────────────┘
```

### ⚙️ Training Process

```
Cell 4 Run করলে:
    ↓
Experiment 1: Exp1_Vanilla
  ├─ Check: state.json আছে?
  │   ├─ No  → 🆕 Fresh start (epoch 1)
  │   └─ Yes → Check status:
  │       ├─ "done" → ✅ Skip (already completed)
  │       └─ "incomplete" → ⚡ Resume from last_epoch
  │
  ├─ Training: Epoch 1 → 100
  │   ├─ Every 5 epochs: Save checkpoint (last.pt)
  │   ├─ Best model: Save best.pt
  │   └─ Update state.json
  │
  └─ Completion: Set status = "done"
    ↓
Experiment 2: Exp2_P2Head
  (Same process)
    ↓
Experiment 3: Exp3_CBAM
  (Same process)
    ↓
Experiment 4: Exp4_BiFPN
  (Same process)
    ↓
Experiment 5: Exp5_WiseIoU
  (Same process)
    ↓
Experiment 6: Exp6_FaceDrone26
  (Same process)
    ↓
All Done! ✅
```

---

## 5. Configuration System

### 🔧 Master Config: `config.yaml`

এই ফাইলে **সব setting** আছে। শুধু এখানে বদলালেই সব experiment এ apply হবে।

#### 📍 Important Settings

```yaml
# ============================================================
#   কোন Dataset Use করবেন
# ============================================================
ablation:
  dataset_yaml: "datasets/WIDER_Face/data.yaml"   # ← এই লাইন বদলান
  
  # Phase 1: WIDER_Face দিয়ে training
  # dataset_yaml: "datasets/WIDER_Face/data.yaml"
  
  # Phase 2: AreoFace-RU দিয়ে fine-tuning
  # dataset_yaml: "datasets/AreoFace-RU/data.yaml"

# ============================================================
#   Training Parameters
# ============================================================
ablation:
  epochs: 100                              # ← Epochs বদলান
  batch: 16                                # ← Batch size
  imgsz: 640                               # ← Image size
  device: 0                                # 0 = GPU, "cpu" = CPU
  pretrained: "yolo26n.pt"                 # Base weights

# ============================================================
#   কোন Experiment চালাবেন
# ============================================================
ablation:
  run:
    exp1_vanilla:     true                 # ← false করলে skip হবে
    exp2_p2head:      true
    exp3_cbam:        true
    exp4_bifpn:       true
    exp5_wiseiou:     true
    exp6_facedrone26: true
```

### 📝 Change করার নিয়ম

| আমি কী change করতে চাই | কোন file | কোন line | Effect |
|------------------------|----------|-----------|--------|
| **Dataset বদলাতে** | `config.yaml` | `ablation.dataset_yaml` | সব 6টা exp এ dataset বদলে যাবে |
| **Epochs বদলাতে** | `config.yaml` | `ablation.epochs` | সব exp এ epochs বদলে যাবে |
| **Batch size বদলাতে** | `run_ablation.ipynb` | Cell 0: `SAFE_BATCH` | GPU memory adjust |
| **Experiment skip করতে** | `config.yaml` | `ablation.run.exp*` | Specific exp skip হবে |
| **Model size বদলাতে** | `config.yaml` | `model.name` | yolo26n/s/m/l/x |
| **Learning rate বদলাতে** | `config.yaml` | `train.lr0` | Training speed বদলে |
| **Image size বদলাতে** | `config.yaml` | `ablation.imgsz` | 640 / 1280 |

---

## 6. Resume & Recovery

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

**Scenario:**
```
Training চলছে:
  Exp1: ✅ Done (100/100)
  Exp2: ⚡ Running (47/100)  ← Computer off!
  Exp3-6: ⏳ Not started
```

**Solution:**

1. **Computer Restart করুন**
2. **Jupyter Notebook open করুন**
3. **Kernel → Restart Kernel**
4. **Cell 0, 1, 2, 3 run করুন** (setup cells)
5. **Cell 4 run করুন** (training cell)

```
Result:
  Exp1: ✅ Skip (already done)
  Exp2: ⚡ Resume from epoch 47 → 100
  Exp3: 🆕 Fresh start
  Exp4-6: Continue normally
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

## 7. Dataset Management

### 📁 Dataset Structure

```
datasets/
├── WIDER_Face/              ← Phase 1 training
│   ├── train/
│   │   ├── images/          (25,759 images)
│   │   └── labels/
│   ├── val/
│   ├── test/
│   └── data.yaml            ← Dataset config
│
├── AreoFace-RU/             ← Phase 2 fine-tuning
│   ├── train/
│   │   ├── images/          (1,048 images)
│   │   └── labels/
│   ├── valid/
│   ├── test/                (282 images) ← Final evaluation
│   └── data.yaml
│
└── Real_world/              ← Optional custom data
    ├── train/
    ├── val/
    └── data.yaml
```

### 🔄 Dataset Change করার নিয়ম

**Step 1:** `config.yaml` open করুন

**Step 2:** এই লাইন বদলান:

```yaml
ablation:
  dataset_yaml: "datasets/WIDER_Face/data.yaml"   # ← এখানে
```

**Options:**
```yaml
# Phase 1: WIDER_Face দিয়ে training
dataset_yaml: "datasets/WIDER_Face/data.yaml"

# Phase 2: AreoFace-RU দিয়ে fine-tuning
dataset_yaml: "datasets/AreoFace-RU/data.yaml"

# Custom dataset
dataset_yaml: "datasets/Real_world/data.yaml"
```

**Step 3:** Save করুন

**Step 4:** Training run করুন — সব experiment এ নতুন dataset use হবে!

---

## 8. Ablation Study

### 🧪 6টা Experiment কী?

| Exp | Model | Components | Purpose |
|-----|-------|------------|---------|
| **1** | Vanilla YOLO26 | Base model only | Baseline |
| **2** | + P2 Head | YOLO26 + P2 | Tiny face detection |
| **3** | + CBAM | YOLO26 + P2 + CBAM | Attention mechanism |
| **4** | + BiFPN | YOLO26 + P2 + CBAM + BiFPN | Multi-scale fusion |
| **5** | + Wise-IoU | YOLO26 + P2 + CBAM + BiFPN + Wise-IoU | Better localization |
| **6** | **FaceDrone26** | **Full model + SR** | **Final proposed model** |

### 📊 Incremental Gain

```
Exp 1  Vanilla YOLO26          ████████░░░░░░░░  (baseline)
Exp 2  + P2 Head               █████████░░░░░░░  (+tiny face)
Exp 3  + CBAM                  ██████████░░░░░░  (+precision)
Exp 4  + BiFPN                 ███████████░░░░░  (+multi-scale)
Exp 5  + Wise-IoU              ████████████░░░░  (+localization)
Exp 6  FaceDrone26 (Full)      ██████████████░░  (+SR inference)
                                ↑
                           mAP@50 →
```

### 🎯 কেন Ablation Study?

**Purpose:** প্রতিটা component এর contribution measure করা

**Method:** একটা একটা করে component যোগ করে result compare করা

**Benefit:** Paper এ দেখাতে পারবেন কোন component কতটা improvement দিয়েছে

---

## 9. Results & Evaluation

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

### 📈 Result Collection

Training শেষে:

```bash
# সব experiment এর result দেখুন
ls results/ablation/

# Specific experiment এর result
cat results/ablation/Exp1_Vanilla/results.csv | tail -1
```

### 📝 Result Table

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

## 10. Troubleshooting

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

## 11. Quick Reference

### 🚀 Training Commands

```bash
# Training শুরু করতে
# Jupyter: Cell 0 → 1 → 2 → 3 → 4 run করুন

# Training status check
ls results/ablation/*/state.json

# GPU check
nvidia-smi

# Training log দেখুন
tail -f results/ablation/Exp1_Vanilla/train.log

# Disk space check
df -h
```

### 📊 Progress Check

```bash
# All experiment status
for exp in results/ablation/*/state.json; do
    echo "$(dirname $exp): $(cat $exp | grep status)"
done
```

### 🔧 Common Changes

```yaml
# Dataset change
config.yaml → ablation.dataset_yaml

# Epochs change
config.yaml → ablation.epochs

# Batch size change
run_ablation.ipynb → Cell 0 → SAFE_BATCH

# Skip experiment
config.yaml → ablation.run.exp* → false
```

---

## 🎓 Summary

### ✅ আপনার কাছে কী আছে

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

### 📞 Quick Help

**Training শুরু করতে:**
```
Jupyter → run_ablation.ipynb → Cell 0-4 run
```

**Dataset বদলাতে:**
```
config.yaml → ablation.dataset_yaml → save
```

**Computer off হলে:**
```
Kernel restart → Cell 0-3 → Cell 4 → Auto-resume
```

**Error হলে:**
```
এই guide এর Section 10 দেখুন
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
*Complete Research Workflow Documentation*  
*Last Updated: May 10, 2026*

---

**🎉 Good luck with your research!**
