# 📋 FaceDrone26 — Quick Reference Guide
## কোথায় কী বদলালে কী হবে

---

## 🗂️ File Structure

```
Drone_Face_Research/
│
├── 📄 config.yaml              ← MASTER CONFIG — সব কিছু এখান থেকে control
├── 📓 run_ablation.ipynb       ← Ablation study চালানোর notebook
├── 📓 train_aeriFace.ipynb     ← Single model training notebook
├── 📓 main.ipynb               ← Full pipeline notebook
├── 📓 prepare_dataset.ipynb    ← Dataset merge করার notebook
│
├── 📄 aeriFace_yolo26.yaml     ← FaceDrone26 final architecture
├── 📄 ablation_study.md        ← Ablation study document
├── 📄 architecture_diagram.md  ← Architecture diagram
│
├── 📁 experiments/             ← Ablation experiment yaml files
│   ├── exp1_vanilla.yaml
│   ├── exp2_p2head.yaml
│   ├── exp3_cbam.yaml
│   ├── exp4_bifpn.yaml
│   ├── exp5_wiseiou.yaml
│   └── exp6_facedrone26.yaml
│
├── 📁 datasets/                ← সব dataset এখানে
│   ├── AreoFace-RU/            (1601 images — drone overhead)
│   ├── Real_world_test_set/    (2135 images — real world)
│   ├── WIDER_Face/             (32210 images — large scale)
│   ├── visdrone/               (VisDrone dataset)
│   ├── wider_face.yaml         ← WIDER_Face dataset config
│   └── aeriFace_combined.yaml  ← Merged dataset config
│
└── 📁 results/                 ← Training results save হয় এখানে
    └── ablation/               ← Ablation experiment results
```

---

## ⚙️ config.yaml — কোথায় কী বদলাবেন

### 1. Model বদলাতে
```yaml
model:
  name: "yolo26n"      # ← এটা বদলান
                       # options: yolo26n / yolo26s / yolo26m / yolo26l / yolo26x
  weights: "yolo26n.pt"  # ← name এর সাথে মিলিয়ে বদলান
```

### 2. নিজের trained model use করতে
```yaml
model:
  custom_weights: "models/best.pt"   # ← আপনার model path দিন
                                     # খালি রাখলে pretrained use হবে
```

### 3. Dataset বদলাতে
```yaml
dataset:
  source: "yaml"                              # ← "yaml" রাখুন
  yaml_path: "datasets/wider_face.yaml"       # ← Phase 1: WIDER_Face
  # yaml_path: "datasets/aeriFace_combined.yaml"  # Phase 2: Drone data
```

| source value | কী হবে |
|-------------|--------|
| `"yaml"` | yaml_path এর dataset use করবে |
| `"custom"` | custom_path folder থেকে নেবে |
| `"roboflow"` | Roboflow থেকে download করবে |
| `"coco"` | COCO sample dataset |

### 4. Training settings বদলাতে
```yaml
train:
  epochs: 100      # ← epoch সংখ্যা
  batch: 16        # ← batch size (GPU memory কম হলে 8 করুন)
  imgsz: 640       # ← image size (ছোট face এর জন্য 1280)
  device: 0        # ← 0=GPU, "cpu"=CPU
  lr0: 0.001       # ← learning rate
  patience: 20     # ← early stopping (এত epoch এ improve না হলে বন্ধ)
```

### 5. Computer off হলে resume করতে
```yaml
train:
  auto_resume: true      # ← true রাখলে auto detect করবে
  checkpoint_every: 5    # ← প্রতি 5 epoch এ save হবে
```

### 6. Ablation study dataset বদলাতে
```yaml
ablation:
  dataset_yaml: "datasets/wider_face.yaml"        # ← Phase 1
  # dataset_yaml: "datasets/aeriFace_combined.yaml" # ← Phase 2 (drone)
```

### 7. কোন Ablation experiment skip করতে
```yaml
ablation:
  run:
    exp1_vanilla:     true    # ← false করলে skip হবে
    exp2_p2head:      true
    exp3_cbam:        false   # ← এটা skip হবে
    exp4_bifpn:       true
    exp5_wiseiou:     true
    exp6_facedrone26: true
```

### 8. Inference source বদলাতে
```yaml
inference:
  source: "data/images/test"   # ← folder
  # source: "video.mp4"        # ← video file
  # source: 0                  # ← webcam
  conf: 0.30                   # ← confidence (কম = বেশি detect, বেশি false positive)
  iou: 0.45                    # ← NMS threshold
```

### 9. Super Resolution চালু করতে
```yaml
super_resolution:
  enabled: true    # ← false → true
  scale: 2         # ← 2x বা 4x

pipeline:
  super_resolution: true   # ← এটাও true করুন
```

### 10. Tracking চালু করতে
```yaml
tracking:
  enabled: true
  tracker: "bytetrack.yaml"

pipeline:
  tracking: true
```

### 11. Model export করতে
```yaml
export:
  enabled: true
  format: "onnx"    # ← onnx / torchscript / tflite / coreml

pipeline:
  export: true
```

---

## 📓 Notebook — কোনটা কখন চালাবেন

| Notebook | কখন চালাবেন |
|----------|-------------|
| `prepare_dataset.ipynb` | প্রথমবার — dataset merge করতে |
| `run_ablation.ipynb` | Ablation study চালাতে (6 experiment) |
| `train_aeriFace.ipynb` | Single model train করতে |
| `main.ipynb` | Full pipeline (train+detect+eval) |

---

## 🧪 Experiment yaml — কোনটা কী

| File | কী আছে | কী নতুন |
|------|--------|---------|
| `exp1_vanilla.yaml` | Standard YOLO26 | Baseline, 3 heads |
| `exp2_p2head.yaml` | + P2 Head | 4th tiny detection head |
| `exp3_cbam.yaml` | + CBAM | Attention layer (layer 11) |
| `exp4_bifpn.yaml` | + BiFPN | 3-way neck fusion |
| `exp5_wiseiou.yaml` | + Wise-IoU | Loss function change |
| `exp6_facedrone26.yaml` | Full model | সব component |

---

## 📁 Dataset yaml — কোনটা কী

| File | Dataset | Images | কখন use করবেন |
|------|---------|--------|---------------|
| `datasets/wider_face.yaml` | WIDER_Face | 25,759 train | Phase 1 — initial training |
| `datasets/aeriFace_combined.yaml` | Merged (all) | ~27,565 train | Phase 2 — fine-tune |
| `datasets/AreoFace-RU/` | Drone overhead | 1,601 | Test/eval only |
| `datasets/Real_world_test_set/` | Real world | 2,135 | Test only |

---

## 🔄 Phase-wise Training Plan

```
Phase 1 (এখন):
  config.yaml → ablation.dataset_yaml: "datasets/wider_face.yaml"
  run_ablation.ipynb → Run All
  → 6 experiment × 100 epoch = WIDER_Face এ train

Phase 2 (Phase 1 শেষে):
  config.yaml → ablation.dataset_yaml: "datasets/aeriFace_combined.yaml"
  run_ablation.ipynb → Run All
  → Same 6 experiment, drone data দিয়ে fine-tune

Phase 3 (Final evaluation):
  train_aeriFace.ipynb → best model দিয়ে AreoFace-RU test
  ablation_study.md → Table fill করুন
```

---

## ⚡ Common Tasks — Quick Commands

**Dataset বদলানো:**
```
config.yaml → ablation.dataset_yaml বদলান → run_ablation.ipynb Run All
```

**Model size বদলানো:**
```
config.yaml → model.name: "yolo26s" → train_aeriFace.ipynb Run All
```

**শুধু Exp6 চালানো:**
```
config.yaml → ablation.run → exp1~5: false, exp6: true → run_ablation.ipynb Run All
```

**Resume করা (computer off হলে):**
```
কিছু বদলাতে হবে না → run_ablation.ipynb Run All → auto resume হবে
```

**Result দেখা:**
```
results/ablation/ExpX_Name/  → weights/best.pt, results.csv, confusion_matrix.png
```

---

## 🔄 Resume System — কীভাবে কাজ করে

### Computer Off হলে কী করবেন

```
Step 1: Jupyter Notebook খুলুন
Step 2: Kernel → Restart Kernel
Step 3: Cell 0, 1, 2, 3 run করুন (setup cells)
Step 4: Cell 4 run করুন (training cell)
```

**✅ Automatic resume হবে যেখানে থেমেছিল!**

### Resume Logic

```
Training শুরু
    ↓
প্রতি experiment check:
    ├─ state.json আছে?
    │   ├─ status = "done" → ✅ Skip (already completed)
    │   └─ status = "incomplete" → ⚡ Resume from last epoch
    │
    └─ state.json নেই?
        └─ 🆕 Fresh start
```

### Example Output

```
🧪 Exp 1: Exp1_Vanilla
⚡ Resuming from epoch 47/100
Epoch 48/100: 100%|██████████| 1610/1610 [05:23<00:00]
```

### State File Location

```
results/ablation/Exp1_Vanilla/state.json
```

**Content:**
```json
{
  "experiment": "Exp1_Vanilla",
  "last_epoch": 47,
  "total_epochs": 100,
  "status": "incomplete",
  "timestamp": "2026-05-10 14:30:00"
}
```

### Safety Features

```
✅ প্রতি 5 epoch এ checkpoint save
✅ state.json auto-update
✅ GPU memory error হলে batch size auto-reduce
✅ Training crash হলে last.pt থেকে resume
✅ Completed experiment skip করে পরেরটা শুরু করে
```

---

## 🛠️ Troubleshooting

### ❌ GPU Error: CUDNN_STATUS_NOT_INITIALIZED

**Solution:**
```python
# run_ablation.ipynb → Cell 0 এ যোগ করুন:
import torch
torch.cuda.empty_cache()
torch.backends.cudnn.benchmark = False
```

### ❌ Out of Memory

**Solution:**
```python
# run_ablation.ipynb → Cell 0 এ:
SAFE_BATCH = 8  # 16 থেকে 8 করুন
```

### ❌ Training Stuck / Frozen

**Solution:**
```
1. Kernel → Interrupt Kernel
2. যদি কাজ না করে: Kernel → Restart Kernel
3. Cell 0-3 run করুন
4. Cell 4 run করুন → Auto-resume হবে
```

### ❌ "Run All" ভুলে Click করেছি

**Solution:**
```
1. Kernel → Restart Kernel
2. Cell 0, 1, 2, 3 manually run করুন
3. Cell 4 run করুন
4. ✅ Resume হবে যেখানে থেমেছিল
```

### ❌ YAML File Missing

**Solution:**
```
Cell 1 run করলেই auto-create হবে
```

---

## 📊 Training Monitoring

### Check Training Status

```bash
# Experiment status দেখুন
ls results/ablation/*/state.json

# GPU usage দেখুন
nvidia-smi

# Training log দেখুন
tail -f results/ablation/Exp1_Vanilla/train.log
```

### Training Metrics

```
Epoch 50/100: 100%|██████████| 1610/1610 [05:23<00:00]
      Class     Images  Instances      Box(P          R      mAP50  mAP50-95)
        all       3226      39720      0.847      0.792      0.856      0.623
                                         ↑          ↑          ↑          ↑
                                    Precision   Recall    Main      Strict
```

**Key Metrics:**
- **mAP@50** — Main metric (higher = better)
- **Precision** — কতগুলো detection সঠিক
- **Recall** — কতগুলো face ধরতে পেরেছে
- **mAP@50-95** — Strict metric (localization quality)

---

## 📝 Important Notes

### Cell Structure in run_ablation.ipynb

```
Cell 0: GPU Fix + Batch Size Setup       ← Setup cell
Cell 1: Config Load + Experiment List    ← Setup cell
Cell 2: Ultralytics Install              ← Setup cell
Cell 3: train_experiment() Function      ← Setup cell
Cell 4: Training Loop (6 experiments)    ← Training cell
```

**Rule:**
- **Cell 0-3** = Setup cells → প্রতিবার kernel restart এ run করতে হবে
- **Cell 4** = Training cell → শুধু একবার run করুন

### Dataset Change করার সময়

```
1. config.yaml → ablation.dataset_yaml বদলান
2. Kernel → Restart Kernel
3. Cell 0-3 run করুন
4. Cell 4 run করুন
```

**✅ সব experiment নতুন dataset দিয়ে শুরু হবে**

---

## 🎯 Expected Timeline

```
Phase 1: WIDER_Face Training
  ├─ 6 experiments × 100 epochs
  ├─ ~10-12 hours (GPU dependent)
  └─ Output: Pretrained weights

Phase 2: Drone Data Fine-tuning
  ├─ 6 experiments × 50 epochs
  ├─ ~5-6 hours
  └─ Output: Final AeriFace-YOLO26

Phase 3: Evaluation
  ├─ Test on AreoFace-RU
  ├─ ~30 minutes
  └─ Output: Paper results
```

---

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| `COMPLETE_RESEARCH_GUIDE.md` | সম্পূর্ণ research documentation |
| `QUICK_REFERENCE.md` | এই ফাইল — quick lookup |
| `ablation_study.md` | Ablation study details |
| `architecture_diagram.md` | Model architecture |
| `01_research_overview.md` | Research overview |

---

*FaceDrone26 © 2026 — Sujan*  
*For detailed documentation, see: COMPLETE_RESEARCH_GUIDE.md*
