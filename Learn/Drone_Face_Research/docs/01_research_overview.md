# AeriFace-YOLO26
## Overhead Face Detection Using YOLO26 with Super-Resolution Enhancement and Drone-Adaptive Training Strategy

**Researcher:** Sujan  
**Year:** 2026  
**Domain:** Computer Vision / UAV Surveillance / Deep Learning

---

## 🔴 Problem Statement (সমস্যা কী)

Drone (UAV) থেকে তোলা ছবিতে মানুষের মুখ শনাক্ত করা অত্যন্ত কঠিন কারণ:

| সমস্যা | কারণ |
|--------|------|
| Tiny face | উপর থেকে দেখলে মুখ মাত্র 8–20px |
| Motion blur | Drone নড়াচড়ার কারণে ঝাপসা |
| Overhead angle | সাধারণ face detector সামনে থেকে দেখার জন্য trained |
| Scale variation | বিভিন্ন উচ্চতায় মুখের আকার ভিন্ন |
| Occlusion | ভিড়ে মুখ আংশিক ঢাকা |
| Lighting | Outdoor আলোর পরিবর্তন |

**বর্তমান সমাধানের সীমাবদ্ধতা:**
- YOLOv5/v8/v11 — overhead face এর জন্য optimize করা নয়
- YOLO এর minimum stride 8px — তার ছোট face miss হয়
- YOLO26 দিয়ে এখনো কোনো drone face research হয়নি ← **Research Gap**

---

## 🟢 আমাদের Solution — AeriFace-YOLO26

```
Drone Image/Video
      ↓
[1] Drone-Adaptive Augmentation (DAA)   ← নতুন
      ↓
[2] Super-Resolution Pre-processing     ← নতুন combination
      ↓
[3] AeriFace-YOLO26                     ← YOLO26 + Tiny Head
      ↓
[4] ByteTrack Multi-Face Tracking
      ↓
Result: Face ID + Bounding Box + Track
```

---

## 🏆 Novel Contributions (নতুন কী করছি)

### Contribution 1: Drone-Adaptive Augmentation (DAA)
> সাধারণ augmentation drone এর real condition simulate করে না।
> আমরা একটা নতুন augmentation pipeline তৈরি করেছি যেটায় আছে:
- Altitude-based scale simulation (20m–120m উচ্চতা)
- Drone motion blur (horizontal + rotational)
- Overhead perspective warping
- Atmospheric haze simulation
- Thermal/IR condition simulation

### Contribution 2: SR-Guided Inference (SRGI)
> পুরো image এ SR apply করলে slow হয়।
> আমরা শুধু **face region** এ SR apply করি:
- First pass: low-conf detection দিয়ে face region খোঁজা
- SR apply: শুধু সেই region এ Real-ESRGAN
- Second pass: enhanced region এ final detection
- ফলে: speed বজায় রেখে accuracy বাড়ে

### Contribution 3: AeriFace-YOLO26 Architecture
> YOLO26 এর standard head 3টা (P3/P4/P5)।
> আমরা একটা extra **P2 tiny head** যোগ করি:
- P2 head: 4–16px face detect করতে পারে
- Attention mechanism: overhead face feature focus
- ফলে: tiny face detection rate উল্লেখযোগ্যভাবে বাড়ে

### Contribution 4: First YOLO26 Benchmark on BirdsEye-RU
> BirdsEye-RU dataset (2025) এ এখনো YOLO26 benchmark নেই।
> আমরাই প্রথম YOLO26 দিয়ে এই dataset এ result দেব।

---

## 📊 Expected Results

| Method | mAP@50 | FPS | Tiny Face |
|--------|--------|-----|-----------|
| YOLOv5-Face | ~72% | 120 | ❌ |
| YOLOv8-Face | ~78% | 95 | ❌ |
| YOLO11-Face | ~81% | 88 | ⚠️ |
| **AeriFace-YOLO26 (Ours)** | **~88%+** | **90+** | **✅** |

---

## 📁 Dataset Plan

| Dataset | Images | Source | Use |
|---------|--------|--------|-----|
| BirdsEye-RU | 2,978 | arxiv 2025 | Primary benchmark |
| WIDER FACE | 32,203 | CVPR 2016 | Pretraining |
| Custom Drone | 500+ | নিজে collect | Fine-tuning |

---

## 🗂️ Research Structure

```
Drone_Face_Research/
├── 01_research_overview.md     ← এই ফাইল
├── 02_dataset_prep.ipynb       ← DAA pipeline
├── 03_model_training.ipynb     ← AeriFace-YOLO26 training
├── 04_super_resolution.ipynb   ← SRGI pipeline
├── 05_tracking.ipynb           ← ByteTrack
├── 06_evaluation.ipynb         ← Benchmark + comparison
├── config.yaml                 ← Master config
└── main.ipynb                  ← Single runner
```

---

## 📝 Target Publication

- IEEE Transactions on Geoscience and Remote Sensing
- CVPR / ICCV Workshop
- Sensors (MDPI) — UAV Special Issue
- arXiv preprint

---

## 🔑 Keywords

`YOLO26` · `Drone Face Detection` · `UAV Surveillance` · `Super Resolution` ·
`Tiny Face Detection` · `Overhead Face` · `ByteTrack` · `AeriFace` ·
`BirdsEye-RU` · `Real-Time Detection`
