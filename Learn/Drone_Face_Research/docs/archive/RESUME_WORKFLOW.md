# 🔄 Resume & Recovery Workflow
## AeriFace-YOLO26 Training System

---

## 📊 Complete Training Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                    TRAINING WORKFLOW                            │
└─────────────────────────────────────────────────────────────────┘

START: Open run_ablation.ipynb
    ↓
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
│      # Resume logic here                                      │
└───────────────────────────────────────────────────────────────┘
    ↓
┌───────────────────────────────────────────────────────────────┐
│  Cell 4: Training Loop                                        │
│  ────────────────────────────────────────────────────────────│
│  for exp in EXPERIMENTS:                                      │
│      train_experiment(exp)  ← Resume check করে               │
└───────────────────────────────────────────────────────────────┘
    ↓
    ├─────────────────────────────────────────────────────────┐
    │  Experiment 1: Exp1_Vanilla                             │
    │  ─────────────────────────────────────────────────────  │
    │  Check: state.json exists?                              │
    │    ├─ No  → 🆕 Fresh start (epoch 1)                    │
    │    └─ Yes → Check status:                               │
    │        ├─ "done" → ✅ Skip                               │
    │        └─ "incomplete" → ⚡ Resume from last_epoch       │
    │                                                          │
    │  Training: Epoch 1 → 100                                │
    │    ├─ Every 5 epochs: Save checkpoint (last.pt)         │
    │    ├─ Best model: Save best.pt                          │
    │    └─ Update state.json                                 │
    │                                                          │
    │  Completion: Set status = "done"                        │
    └─────────────────────────────────────────────────────────┘
    ↓
    ├─────────────────────────────────────────────────────────┐
    │  Experiment 2: Exp2_P2Head                              │
    │  (Same resume logic)                                    │
    └─────────────────────────────────────────────────────────┘
    ↓
    ├─────────────────────────────────────────────────────────┐
    │  Experiment 3: Exp3_CBAM                                │
    │  (Same resume logic)                                    │
    └─────────────────────────────────────────────────────────┘
    ↓
    ├─────────────────────────────────────────────────────────┐
    │  Experiment 4: Exp4_BiFPN                               │
    │  (Same resume logic)                                    │
    └─────────────────────────────────────────────────────────┘
    ↓
    ├─────────────────────────────────────────────────────────┐
    │  Experiment 5: Exp5_WiseIoU                             │
    │  (Same resume logic)                                    │
    └─────────────────────────────────────────────────────────┘
    ↓
    └─────────────────────────────────────────────────────────┐
      │  Experiment 6: Exp6_FaceDrone26 (Full)                │
      │  (Same resume logic)                                  │
      └─────────────────────────────────────────────────────────┘
    ↓
END: All experiments completed
```

---

## 🔄 Resume Logic — Detailed

```
┌─────────────────────────────────────────────────────────────────┐
│              train_experiment() FUNCTION                        │
└─────────────────────────────────────────────────────────────────┘

Input: exp_name, yaml_file, epochs, batch, ...
    ↓
Step 1: Check state.json
    ↓
    ├─ File exists? ──────────────────────────────────────┐
    │                                                      │
    YES                                                   NO
    ↓                                                      ↓
    Read state.json                              Create new state.json
    ↓                                                      ↓
    Check status:                                 status = "incomplete"
    ├─ "done"                                     last_epoch = 0
    │   ↓                                                  ↓
    │   Print: "✅ Already completed"            Step 2: Fresh Start
    │   Return (skip)                                     ↓
    │                                             model = YOLO(yaml_file)
    └─ "incomplete"                               model.train(
        ↓                                             data=dataset,
        last_epoch = state["last_epoch"]              epochs=epochs,
        ↓                                             batch=batch,
        Step 2: Resume Training                       ...
        ↓                                         )
        Check: last.pt exists?                          ↓
        ├─ Yes                                    During training:
        │   ↓                                       ├─ Every epoch:
        │   model = YOLO(yaml_file)                │   └─ Update state.json
        │   model.train(                           │       (last_epoch++)
        │       data=dataset,                      │
        │       epochs=epochs,                     ├─ Every 5 epochs:
        │       batch=batch,                       │   └─ Save last.pt
        │       resume=True  ← KEY                 │
        │   )                                      └─ Best model:
        │   ↓                                          └─ Save best.pt
        │   Print: "⚡ Resuming from epoch X"              ↓
        │                                          Training complete
        └─ No                                              ↓
            ↓                                      Update state.json:
            Print: "⚠️ Checkpoint missing"         status = "done"
            Fresh start                                    ↓
                                                   Return
```

---

## 💾 State File Structure

### Location
```
results/ablation/
├── Exp1_Vanilla/
│   ├── weights/
│   │   ├── best.pt          ← Best model (highest mAP)
│   │   └── last.pt          ← Last checkpoint (resume point)
│   ├── results.csv          ← Training metrics
│   ├── confusion_matrix.png
│   ├── PR_curve.png
│   └── state.json           ← Resume info ★
├── Exp2_P2Head/
│   └── state.json
├── Exp3_CBAM/
│   └── state.json
...
```

### state.json Content

**During Training:**
```json
{
  "experiment": "Exp1_Vanilla",
  "yaml_file": "exp1_vanilla.yaml",
  "dataset": "datasets/wider_face.yaml",
  "last_epoch": 47,
  "total_epochs": 100,
  "status": "incomplete",
  "timestamp": "2026-05-10 14:30:00",
  "batch_size": 16,
  "image_size": 640
}
```

**After Completion:**
```json
{
  "experiment": "Exp1_Vanilla",
  "yaml_file": "exp1_vanilla.yaml",
  "dataset": "datasets/wider_face.yaml",
  "last_epoch": 100,
  "total_epochs": 100,
  "status": "done",  ← Changed
  "timestamp": "2026-05-10 18:45:00",
  "batch_size": 16,
  "image_size": 640,
  "final_map50": 0.856,
  "final_map50_95": 0.623
}
```

---

## 🔌 Computer Off Scenario

```
┌─────────────────────────────────────────────────────────────────┐
│                  SCENARIO: Computer Off                         │
└─────────────────────────────────────────────────────────────────┘

Training Running:
  Exp1: ✅ Done (100/100)
  Exp2: ⚡ Running (47/100)  ← Computer off here!
  Exp3: ⏳ Not started
  Exp4: ⏳ Not started
  Exp5: ⏳ Not started
  Exp6: ⏳ Not started

Computer Off → Power Loss
    ↓
Files Saved:
  ✅ Exp1/state.json (status: "done")
  ✅ Exp2/state.json (status: "incomplete", last_epoch: 47)
  ✅ Exp2/weights/last.pt (epoch 47 checkpoint)
  ✅ Exp2/weights/best.pt (best model so far)

─────────────────────────────────────────────────────────────────

Computer Restart → Open Jupyter
    ↓
Kernel → Restart Kernel
    ↓
Cell 0 → Run (GPU fix)
Cell 1 → Run (Config load)
Cell 2 → Run (Install)
Cell 3 → Run (Function define)
Cell 4 → Run (Training loop)
    ↓
Training Loop Starts:
    ↓
    ├─ Exp1 check:
    │   └─ state.json: status = "done"
    │       → ✅ Skip (print: "Already completed")
    │
    ├─ Exp2 check:
    │   └─ state.json: status = "incomplete", last_epoch = 47
    │       └─ last.pt exists
    │           → ⚡ Resume (print: "Resuming from epoch 47/100")
    │           → Training continues: Epoch 48 → 100
    │
    ├─ Exp3 check:
    │   └─ No state.json
    │       → 🆕 Fresh start (Epoch 1 → 100)
    │
    └─ Exp4, 5, 6: Same logic
```

---

## 🛡️ Safety Mechanisms

### 1. Checkpoint Frequency

```python
# config.yaml
train:
  checkpoint_every: 5  # প্রতি 5 epoch এ save

# Result:
Epoch 5  → Save last.pt
Epoch 10 → Save last.pt
Epoch 15 → Save last.pt
...
```

**Benefit:** Maximum 5 epoch loss (computer off হলে)

---

### 2. Best Model Tracking

```python
# Automatic best model save
if current_map50 > best_map50:
    save("best.pt")
    best_map50 = current_map50
```

**Benefit:** সবসময় best model available

---

### 3. State Auto-Update

```python
# প্রতি epoch শেষে:
state["last_epoch"] = current_epoch
state["timestamp"] = now()
save_json(state, "state.json")
```

**Benefit:** Real-time progress tracking

---

### 4. GPU Memory Auto-Adjust

```python
# Cell 0 এ:
SAFE_BATCH = 16

# Training এ:
try:
    model.train(batch=SAFE_BATCH)
except OutOfMemoryError:
    SAFE_BATCH = SAFE_BATCH // 2  # 16 → 8
    model.train(batch=SAFE_BATCH)
```

**Benefit:** GPU memory error এ auto-recover

---

## 📊 Progress Monitoring

### Check All Experiment Status

```bash
# Terminal command:
for exp in results/ablation/*/state.json; do
    echo "$(dirname $exp): $(jq -r '.status' $exp) - Epoch $(jq -r '.last_epoch' $exp)/$(jq -r '.total_epochs' $exp)"
done
```

**Output:**
```
Exp1_Vanilla: done - Epoch 100/100
Exp2_P2Head: incomplete - Epoch 47/100
Exp3_CBAM: incomplete - Epoch 0/100
Exp4_BiFPN: incomplete - Epoch 0/100
Exp5_WiseIoU: incomplete - Epoch 0/100
Exp6_FaceDrone26: incomplete - Epoch 0/100
```

---

### Real-time Training Monitor

```bash
# Watch GPU usage
watch -n 1 nvidia-smi

# Watch training log
tail -f results/ablation/Exp2_P2Head/train.log

# Watch state file
watch -n 5 cat results/ablation/Exp2_P2Head/state.json
```

---

## 🎯 Common Scenarios

### Scenario 1: Normal Training (No Interruption)

```
Cell 4 run → Exp1 → Exp2 → Exp3 → Exp4 → Exp5 → Exp6 → Done
Time: ~10-12 hours
```

---

### Scenario 2: Computer Off at Exp3

```
Cell 4 run → Exp1 ✅ → Exp2 ✅ → Exp3 (50/100) → Computer Off

Restart:
Cell 0-3 → Cell 4 run
  → Exp1 ✅ Skip
  → Exp2 ✅ Skip
  → Exp3 ⚡ Resume (50 → 100)
  → Exp4 🆕 Fresh
  → Exp5 🆕 Fresh
  → Exp6 🆕 Fresh
  → Done
```

---

### Scenario 3: GPU Error at Exp2

```
Cell 4 run → Exp1 ✅ → Exp2 (20/100) → GPU Error

Fix:
Cell 0: SAFE_BATCH = 8  (16 থেকে কমান)
Cell 1-3 → Cell 4 run
  → Exp1 ✅ Skip
  → Exp2 ⚡ Resume (20 → 100) with batch=8
  → Exp3-6 continue
```

---

### Scenario 4: "Run All" ভুলে Click

```
"Run All" click → সব cell একসাথে run → Kernel hang

Fix:
Kernel → Restart Kernel
Cell 0 → Run
Cell 1 → Run
Cell 2 → Run
Cell 3 → Run
Cell 4 → Run
  → Auto-resume হবে
```

---

## ✅ Best Practices

1. **Setup cells (0-3) সবসময় run করুন** kernel restart এর পর
2. **Training cell (4) শুধু একবার run করুন** — multiple click করবেন না
3. **state.json delete করবেন না** — resume info থাকে
4. **last.pt backup রাখুন** — important checkpoint
5. **GPU monitor করুন** — nvidia-smi দিয়ে
6. **Disk space check করুন** — training এ অনেক space লাগে

---

## 🚨 What NOT to Do

❌ Cell 4 multiple times click করা  
❌ state.json manually edit করা  
❌ Training চলার সময় config.yaml বদলানো  
❌ results/ folder delete করা training চলার সময়  
❌ Kernel restart করা training চলার সময় (unless stuck)  

---

*AeriFace-YOLO26 © 2026 — Sujan*  
*Resume & Recovery System Documentation*
