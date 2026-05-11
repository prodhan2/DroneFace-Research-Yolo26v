# 🚁 AeriFace-YOLO26 Research Project
## Overhead Face Detection Using YOLO26 with Super-Resolution Enhancement

**Researcher:** Sujan  
**Year:** 2026  
**Status:** Training Phase  
**Last Updated:** May 10, 2026

---

## 📚 Documentation Index

### 🚀 Quick Start

| Document | Purpose | When to Read |
|----------|---------|--------------|
| **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** | দ্রুত lookup guide | প্রথমে এটা পড়ুন |
| **[RESUME_WORKFLOW.md](RESUME_WORKFLOW.md)** | Resume system বিস্তারিত | Computer off হলে |
| **[COMPLETE_RESEARCH_GUIDE.md](COMPLETE_RESEARCH_GUIDE.md)** | সম্পূর্ণ documentation | সব কিছু জানতে |

### 📖 Research Documentation

| Document | Content |
|----------|---------|
| [01_research_overview.md](01_research_overview.md) | Research overview, problem, solution |
| [ablation_study.md](ablation_study.md) | Ablation study details, experiments |
| [architecture_diagram.md](architecture_diagram.md) | Model architecture, layer-by-layer |

### 📓 Notebooks

| Notebook | Purpose |
|----------|---------|
| [run_ablation.ipynb](run_ablation.ipynb) | **Main training notebook** (6 experiments) |
| [02_dataset_prep.ipynb](02_dataset_prep.ipynb) | Dataset preparation & merging |
| [03_model_training.ipynb](03_model_training.ipynb) | Single model training |
| [04_super_resolution.ipynb](04_super_resolution.ipynb) | SR pipeline |
| [05_tracking.ipynb](05_tracking.ipynb) | ByteTrack integration |
| [06_evaluation.ipynb](06_evaluation.ipynb) | Evaluation & metrics |

### ⚙️ Configuration Files

| File | Purpose |
|------|---------|
| [config.yaml](config.yaml) | **Master config** — সব setting এখানে |
| [exp1_vanilla.yaml](exp1_vanilla.yaml) | Experiment 1: Baseline YOLO26 |
| [exp2_p2head.yaml](exp2_p2head.yaml) | Experiment 2: + P2 Head |
| [exp3_cbam.yaml](exp3_cbam.yaml) | Experiment 3: + CBAM |
| [exp4_bifpn.yaml](exp4_bifpn.yaml) | Experiment 4: + BiFPN |
| [exp5_wiseiou.yaml](exp5_wiseiou.yaml) | Experiment 5: + Wise-IoU |
| [exp6_facedrone26.yaml](exp6_facedrone26.yaml) | Experiment 6: Full model |

---

## 🎯 Research Goal

**Problem:** Drone থেকে তোলা ছবিতে tiny face (4-16px) detect করা যায় না standard YOLO26 দিয়ে।

**Solution:** AeriFace-YOLO26 — একটা novel architecture যেখানে আছে:
- ✅ P2 Tiny Detection Head (160×160 feature map)
- ✅ CBAM Attention (overhead angle এ focus)
- ✅ BiFPN Neck (multi-scale fusion)
- ✅ Wise-IoU Loss (tiny face এ বেশি weight)
- ✅ SR-Guided Inference (face region only SR)

**Expected Result:** mAP@50 ~88%+ (baseline ~72%)

---

## 🚀 Quick Start Guide

### 1️⃣ First Time Training

```python
# Open: run_ablation.ipynb

# Run cells in order:
Cell 0 → GPU fix + batch size setup
Cell 1 → Config load + experiment list
Cell 2 → Install ultralytics
Cell 3 → Define train_experiment() function
Cell 4 → Start training (6 experiments)

# Wait: ~10-12 hours for completion
```

### 2️⃣ Resume After Computer Off

```python
# Same steps — automatic resume!

Kernel → Restart Kernel
Cell 0 → Run
Cell 1 → Run
Cell 2 → Run
Cell 3 → Run
Cell 4 → Run  ← Resumes from last epoch

# Output:
# 🧪 Exp 1: Exp1_Vanilla
# ⚡ Resuming from epoch 47/100
# Epoch 48/100 ...
```

### 3️⃣ Change Dataset

```yaml
# Edit: config.yaml

ablation:
  dataset_yaml: "datasets/wider_face.yaml"  # ← Change this line
  # Options:
  # - "datasets/wider_face.yaml"        (Phase 1: WIDER_Face)
  # - "datasets/aeriFace_combined.yaml" (Phase 2: Drone data)
```

Then restart kernel and run Cell 0-4.

---

## 📊 Project Structure

```
Drone_Face_Research/
│
├── 📚 DOCUMENTATION
│   ├── README.md                      ← This file (index)
│   ├── QUICK_REFERENCE.md             ← Quick lookup guide
│   ├── RESUME_WORKFLOW.md             ← Resume system details
│   ├── COMPLETE_RESEARCH_GUIDE.md     ← Complete documentation
│   ├── 01_research_overview.md        ← Research overview
│   ├── ablation_study.md              ← Ablation study
│   └── architecture_diagram.md        ← Architecture
│
├── 📓 NOTEBOOKS
│   ├── run_ablation.ipynb             ← Main training (6 exp)
│   ├── 02_dataset_prep.ipynb          ← Dataset prep
│   ├── 03_model_training.ipynb        ← Single model train
│   ├── 04_super_resolution.ipynb      ← SR pipeline
│   ├── 05_tracking.ipynb              ← ByteTrack
│   └── 06_evaluation.ipynb            ← Evaluation
│
├── ⚙️ CONFIG FILES
│   ├── config.yaml                    ← Master config
│   ├── exp1_vanilla.yaml              ← Exp 1 config
│   ├── exp2_p2head.yaml               ← Exp 2 config
│   ├── exp3_cbam.yaml                 ← Exp 3 config
│   ├── exp4_bifpn.yaml                ← Exp 4 config
│   ├── exp5_wiseiou.yaml              ← Exp 5 config
│   └── exp6_facedrone26.yaml          ← Exp 6 config (full)
│
├── 📁 DATASETS
│   ├── WIDER_Face/                    ← Phase 1 (25,759 images)
│   ├── AreoFace-RU/                   ← Phase 2 (1,601 images)
│   └── Real_world_test_set/           ← Test (2,135 images)
│
└── 📊 RESULTS
    └── ablation/
        ├── Exp1_Vanilla/
        │   ├── weights/
        │   │   ├── best.pt            ← Best model
        │   │   └── last.pt            ← Last checkpoint
        │   ├── results.csv            ← Training metrics
        │   └── state.json             ← Resume info
        ├── Exp2_P2Head/
        ├── Exp3_CBAM/
        ├── Exp4_BiFPN/
        ├── Exp5_WiseIoU/
        └── Exp6_FaceDrone26/          ← Final model
```

---

## 🧪 Ablation Study — 6 Experiments

| Exp | Model Configuration | Purpose |
|-----|---------------------|---------|
| 1 | Vanilla YOLO26 | Baseline (3 detection heads) |
| 2 | + P2 Head | Tiny face detection (4th head) |
| 3 | + CBAM | Attention mechanism |
| 4 | + BiFPN | Multi-scale feature fusion |
| 5 | + Wise-IoU | Better localization for tiny faces |
| 6 | **FaceDrone26 (Full)** | **All components + SR** |

**Training Plan:**
```
Phase 1: WIDER_Face (100 epochs)
  → Pretrained weights

Phase 2: AreoFace-RU (50 epochs)
  → Fine-tuned weights

Phase 3: Evaluation
  → Paper results
```

---

## 🔄 Resume System

### How It Works

```
Training শুরু
    ↓
প্রতি experiment check:
    ├─ state.json আছে?
    │   ├─ status = "done" → ✅ Skip
    │   └─ status = "incomplete" → ⚡ Resume from last epoch
    │
    └─ state.json নেই?
        └─ 🆕 Fresh start
```

### Safety Features

✅ প্রতি 5 epoch এ checkpoint save  
✅ state.json auto-update  
✅ GPU memory error হলে batch size auto-reduce  
✅ Training crash হলে last.pt থেকে resume  
✅ Completed experiment skip করে পরেরটা শুরু করে  

**Details:** See [RESUME_WORKFLOW.md](RESUME_WORKFLOW.md)

---

## 📝 Common Tasks

### Change Dataset

```yaml
# config.yaml
ablation:
  dataset_yaml: "datasets/wider_face.yaml"  # ← Change this
```

### Change Epochs

```yaml
# config.yaml
ablation:
  epochs: 100  # ← Change this
```

### Change Batch Size

```python
# run_ablation.ipynb → Cell 0
SAFE_BATCH = 16  # ← Change this (8 if GPU memory low)
```

### Skip Experiment

```yaml
# config.yaml
ablation:
  run:
    exp1_vanilla:     true
    exp2_p2head:      false  # ← Skip this
    exp3_cbam:        true
```

**Details:** See [QUICK_REFERENCE.md](QUICK_REFERENCE.md)

---

## 🛠️ Troubleshooting

### ❌ GPU Error: CUDNN_STATUS_NOT_INITIALIZED

```python
# run_ablation.ipynb → Cell 0
import torch
torch.cuda.empty_cache()
torch.backends.cudnn.benchmark = False
```

### ❌ Out of Memory

```python
# run_ablation.ipynb → Cell 0
SAFE_BATCH = 8  # Reduce from 16 to 8
```

### ❌ Training Stuck

```
Kernel → Restart Kernel
Cell 0-3 → Run
Cell 4 → Run (auto-resume)
```

### ❌ "Run All" ভুলে Click করেছি

```
Kernel → Restart Kernel
Cell 0, 1, 2, 3 manually run
Cell 4 run
✅ Resume হবে
```

**Details:** See [COMPLETE_RESEARCH_GUIDE.md](COMPLETE_RESEARCH_GUIDE.md) → Section 9

---

## 📊 Training Monitoring

```bash
# Check experiment status
ls results/ablation/*/state.json

# GPU usage
nvidia-smi

# Training log
tail -f results/ablation/Exp1_Vanilla/train.log

# Disk space
df -h
```

---

## 📈 Expected Results

### Baseline vs Proposed

| Method | mAP@50 | mAP@50-95 | Tiny Face | FPS |
|--------|--------|-----------|-----------|-----|
| YOLO26 (baseline) | ~72% | ~45% | ❌ | ~100 |
| **AeriFace-YOLO26** | **~88%+** | **~65%+** | **✅** | **~90** |

### Ablation Study Results

Training শেষে এই table পূরণ করুন:

| Exp | Model | mAP@50 | Tiny Face |
|-----|-------|--------|-----------|
| 1 | Vanilla | — | ❌ |
| 2 | + P2 | — | ⚠️ |
| 3 | + CBAM | — | ⚠️ |
| 4 | + BiFPN | — | ✅ |
| 5 | + Wise-IoU | — | ✅ |
| 6 | **Full** | **—** | **✅** |

---

## 🎓 Research Contributions

1. ✅ **First YOLO26-based drone face detection**
2. ✅ **Novel P2 tiny head architecture**
3. ✅ **SR-Guided Inference (SRGI) pipeline**
4. ✅ **Comprehensive ablation study**
5. ✅ **Benchmark on AreoFace-RU dataset**

**Target Publication:** IEEE TGRS / CVPR Workshop / Sensors (MDPI)

---

## 📞 Quick Links

- **Quick Start:** [QUICK_REFERENCE.md](QUICK_REFERENCE.md)
- **Resume Guide:** [RESUME_WORKFLOW.md](RESUME_WORKFLOW.md)
- **Full Documentation:** [COMPLETE_RESEARCH_GUIDE.md](COMPLETE_RESEARCH_GUIDE.md)
- **Research Overview:** [01_research_overview.md](01_research_overview.md)
- **Ablation Study:** [ablation_study.md](ablation_study.md)
- **Architecture:** [architecture_diagram.md](architecture_diagram.md)

---

## 🎯 Next Steps

1. ✅ Read [QUICK_REFERENCE.md](QUICK_REFERENCE.md)
2. ✅ Open `run_ablation.ipynb`
3. ✅ Run Cell 0-3 (setup)
4. ✅ Run Cell 4 (training)
5. ⏳ Wait ~10-12 hours
6. 📊 Collect results
7. 📝 Write paper

---

## 📧 Contact

**Researcher:** Sujan  
**Institution:** [Your Institution]  
**Email:** [Your Email]  
**GitHub:** [Your GitHub]

---

## 📜 License

© 2026 Sujan — AeriFace-YOLO26 Research Project

---

**🎉 Good luck with your research!**

*For detailed instructions, start with [QUICK_REFERENCE.md](QUICK_REFERENCE.md)*
