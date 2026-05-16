# 🚀 Fine-tuning Quick Start

**সমস্যা:** Jupyter notebook এ epoch progress দেখতে পাচ্ছেন না?  
**সমাধান:** Terminal থেকে directly run করুন!

---

## 🎯 Option 1: Terminal থেকে Run করুন (Recommended)

### এটা সবচেয়ে সহজ এবং epoch progress clearly দেখতে পারবেন!

```bash
# Terminal open করুন এবং run করুন:
cd "/home/cse/Music/Sujan Yolo Reseach/Learn/Drone_Face_Research"
python start_fine_tuning.py
```

### আপনি দেখবেন:

```
======================================================================
  🎯 FINE-TUNING — Real-world Dataset
======================================================================

✅ GPU: NVIDIA GeForce RTX 3060 (6144 MB)
✅ Batch size: 6

📋 Configuration:
   Base: Exp3_CBAM (0.6633 mAP@50)
   Dataset: Real_world_test_set
   Epochs: 50
   LR: 0.0001 (10x lower)
   Freeze: First 10 layers
   Batch: 6

======================================================================
  🚀 Starting Fine-tuning...
======================================================================

⏱️  This will take 2-4 hours. You will see epoch progress below.

📂 Loading base model...
✅ Base model loaded, starting training...

Epoch    GPU_mem   box_loss   cls_loss   dfl_loss  Instances   Size
  1/50     2.5G      1.234      0.567      0.890        123     640
  2/50     2.5G      1.123      0.534      0.856        125     640
  3/50     2.5G      1.089      0.512      0.834        128     640
  4/50     2.5G      1.056      0.498      0.812        130     640
  ...
```

### ✅ সুবিধা:
- ✅ **Epoch progress clearly দেখতে পারবেন**
- ✅ Real-time updates
- ✅ GPU memory usage দেখতে পারবেন
- ✅ Losses কমছে কিনা দেখতে পারবেন
- ✅ Ctrl+C চাপলে safely stop হবে এবং resume করতে পারবেন

---

## 🎯 Option 2: Jupyter Notebook (যদি terminal পছন্দ না হয়)

### Step 1: Notebook Open করুন
```bash
jupyter notebook fine_tune_realworld_v2.ipynb
```

### Step 2: Kernel Restart করুন
```
Menu → Kernel → Restart Kernel
```

### Step 3: Cell 1 Run করুন
```
Cell 1 select করুন
Shift + Enter চাপুন
```

### ⚠️ Jupyter এ epoch progress কম দেখায়

Jupyter notebook এ কখনো কখনো output buffer হয়ে যায়, তাই epoch progress real-time দেখা যায় না। এজন্য **Terminal method (Option 1) recommended**।

---

## 📊 Training Monitor করুন

### অন্য Terminal Open করুন এবং:

```bash
cd "/home/cse/Music/Sujan Yolo Reseach/Learn/Drone_Face_Research"

# Training status check করুন:
python check_training_status.py

# অথবা continuous monitor করুন:
watch -n 30 python check_training_status.py
```

### GPU Usage দেখুন:
```bash
watch -n 1 nvidia-smi
```

### Files Monitor করুন:
```bash
watch -n 10 "ls -lh runs/detect/results/fine_tuning/realworld_finetune/weights/ 2>/dev/null || echo 'Training not started yet'"
```

---

## ⏸️ Training Stop করতে চান?

### Terminal এ:
```
Ctrl + C চাপুন
```

Training safely stop হবে এবং checkpoint save হবে।

### Resume করতে:
```bash
python start_fine_tuning.py
```

Automatically যেখান থেকে বন্ধ হয়েছিল সেখান থেকে শুরু হবে! ✅

---

## ✅ Training Complete হয়েছে কিনা Check করুন

### Method 1: Script দিয়ে
```bash
python check_training_status.py
```

### Method 2: File Check
```bash
ls -lh runs/detect/results/fine_tuning/realworld_finetune/weights/best.pt
```

যদি `best.pt` দেখায়, তাহলে training complete! ✅

---

## 📊 Results দেখুন

### Training complete হলে:

```bash
# Results CSV দেখুন:
tail -20 runs/detect/results/fine_tuning/realworld_finetune/results.csv

# Evaluation করুন:
python -c "
from ultralytics import YOLO

print('\\n📊 Evaluating Fine-tuned Model...\\n')

model = YOLO('runs/detect/results/fine_tuning/realworld_finetune/weights/best.pt')
results = model.val(data='datasets/Real_world_test_set/data.yaml')

print(f'\\n✅ Results:')
print(f'   mAP@50:    {results.box.map50:.4f}')
print(f'   mAP@50-95: {results.box.map:.4f}')
print(f'   Precision: {results.box.mp:.4f}')
print(f'   Recall:    {results.box.mr:.4f}')

base_map50 = 0.6633
improvement = ((results.box.map50 - base_map50) / base_map50) * 100
print(f'\\n📈 Improvement: {improvement:+.2f}%')
"
```

---

## 🆘 Troubleshooting

### Problem 1: "No module named 'ultralytics'"

**Solution:**
```bash
pip install ultralytics
```

### Problem 2: GPU Out of Memory

**Solution:**

Edit `start_fine_tuning.py` এবং batch size কমান:
```python
# Line ~50 এর কাছে:
SAFE_BATCH = 4  # বা 2
```

### Problem 3: Dataset Not Found

**Solution:**

Check dataset path:
```bash
ls -la datasets/Real_world_test_set/data.yaml
```

### Problem 4: Base Model Not Found

**Solution:**

Check base model:
```bash
ls -la runs/detect/results/ablation/Exp3_CBAM/weights/best.pt
```

---

## 💡 Pro Tips

### Tip 1: Screen/Tmux ব্যবহার করুন

Training long time চলবে, তাই screen/tmux ব্যবহার করুন:

```bash
# Screen start করুন:
screen -S finetuning

# Training শুরু করুন:
python start_fine_tuning.py

# Detach করুন (training চলতে থাকবে):
Ctrl+A, তারপর D

# পরে আবার attach করুন:
screen -r finetuning
```

### Tip 2: Log File এ Save করুন

```bash
python start_fine_tuning.py 2>&1 | tee fine_tuning.log
```

এতে terminal output এবং file উভয়েই save হবে।

### Tip 3: Background এ Run করুন

```bash
nohup python start_fine_tuning.py > fine_tuning.log 2>&1 &

# Progress দেখুন:
tail -f fine_tuning.log
```

---

## 📝 Summary

### ✅ Recommended Method:

```bash
# Terminal open করুন:
cd "/home/cse/Music/Sujan Yolo Reseach/Learn/Drone_Face_Research"

# Training শুরু করুন:
python start_fine_tuning.py

# Epoch progress দেখবেন real-time!
```

### ⏱️ Time:
- 2-4 hours

### 📊 Expected:
- Base: 0.6633 mAP@50
- Fine-tuned: 0.68-0.70 mAP@50
- Improvement: +2-5%

### 🎯 After Training:
```bash
# Check results:
python check_training_status.py

# Use model:
runs/detect/results/fine_tuning/realworld_finetune/weights/best.pt
```

---

**Ready? Terminal open করুন এবং শুরু করুন! 🚀**

```bash
python start_fine_tuning.py
```
