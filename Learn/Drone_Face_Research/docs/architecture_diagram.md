# AeriFace-YOLO26 — Architecture Diagram
**Paper:** AeriFace: Overhead Face Detection Using YOLO26 with Super-Resolution Enhancement and Drone-Adaptive Training Strategy  
**Author:** Sujan | **Year:** 2026

---

## 🏗️ Full Pipeline Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                    AERIFACEFACE-YOLO26 PIPELINE                 │
└─────────────────────────────────────────────────────────────────┘

  📷 Drone Image (640×640)
         │
         ▼
  ┌─────────────────┐
  │  Super-Resolution│  ← Real-ESRGAN (optional, 2x/4x)
  │  Pre-processing  │    tiny face enhance করে
  └────────┬────────┘
           │
           ▼
  ┌─────────────────────────────────────────────────────────────┐
  │                    BACKBONE (YOLO26)                        │
  └─────────────────────────────────────────────────────────────┘
           │
           ▼
  ┌──────────────────────────────────────────────────────────────┐
  │                    NECK (BiFPN-style)                        │
  └──────────────────────────────────────────────────────────────┘
           │
           ▼
  ┌──────────────────────────────────────────────────────────────┐
  │              4-SCALE DETECTION HEADS                         │
  │   P2(tiny) │ P3(small) │ P4(medium) │ P5(large)             │
  └──────────────────────────────────────────────────────────────┘
           │
           ▼
  ┌─────────────────┐
  │  ByteTrack      │  ← Multi-face tracking (video)
  │  Tracking       │
  └─────────────────┘
           │
           ▼
  📦 Output: Face BBox + Track ID + Confidence
```

---

## 🧠 Backbone — YOLO26 Feature Extractor

```
Input Image (640×640×3)
        │
        ▼
┌───────────────────────────────────────────────────────────┐
│  Layer 0 │ Conv(64, 3×3, s=2)  │ Output: 320×320×64      │  P1/2
├───────────────────────────────────────────────────────────┤
│  Layer 1 │ Conv(128, 3×3, s=2) │ Output: 160×160×128     │  P2/4  ★
├───────────────────────────────────────────────────────────┤
│  Layer 2 │ C3k2(256) ×3        │ Output: 160×160×256     │
├───────────────────────────────────────────────────────────┤
│  Layer 3 │ Conv(256, 3×3, s=2) │ Output: 80×80×256       │  P3/8
├───────────────────────────────────────────────────────────┤
│  Layer 4 │ C3k2(512) ×6        │ Output: 80×80×512       │
├───────────────────────────────────────────────────────────┤
│  Layer 5 │ Conv(512, 3×3, s=2) │ Output: 40×40×512       │  P4/16
├───────────────────────────────────────────────────────────┤
│  Layer 6 │ C3k2(512) ×6        │ Output: 40×40×512       │
├───────────────────────────────────────────────────────────┤
│  Layer 7 │ Conv(1024, 3×3, s=2)│ Output: 20×20×1024      │  P5/32
├───────────────────────────────────────────────────────────┤
│  Layer 8 │ C3k2(1024) ×3       │ Output: 20×20×1024      │
├───────────────────────────────────────────────────────────┤
│  Layer 9 │ SPPF(1024, k=5)     │ Output: 20×20×1024      │  Multi-scale pooling
├───────────────────────────────────────────────────────────┤
│  Layer10 │ C2PSA(1024) ×3      │ Output: 20×20×1024      │  Attention ★
└───────────────────────────────────────────────────────────┘

★ P2 (160×160) — tiny face features সংরক্ষণ করে
★ C2PSA — overhead face এর জন্য attention mechanism
```

---

## 🔗 Neck — BiFPN-style Feature Pyramid

```
                    BACKBONE OUTPUT
          P2          P3          P4          P5
       160×160      80×80       40×40       20×20
       (ch=256)    (ch=512)    (ch=512)   (ch=1024)
          │           │           │           │
          │           │           │           │
          │    ┌──────┘           │           │
          │    │   TOP-DOWN PATH  │           │
          │    │                  │           │
          │    │    ┌─────────────┘           │
          │    │    │  Upsample(2×)           │
          │    │    │  + Concat(P4)           │
          │    │    │  + C3k2 → P4_feat       │
          │    │    │                         │
          │    │    │  Upsample(2×)           │
          │    │    │  + Concat(P3)           │
          │    │    │  + C3k2 → P3_feat       │
          │    │    │                         │
          │    │  ★ Upsample(2×)  ← NEW      │
          │    │    + Concat(P2)              │
          │    │    + C3k2 → P2_feat          │
          │    │    (160×160×128)             │
          │    │         │                   │
          │    │    BOTTOM-UP PATH            │
          │    │         │                   │
          │    │    Conv(s=2) → 80×80         │
          │    │    + Concat(P3_feat)         │
          │    │    + C3k2 → P3_fused         │
          │    │                              │
          │    │    Conv(s=2) → 40×40         │
          │    │    + Concat(P4_feat)         │
          │    │    + C3k2 → P4_fused         │
          │    │                              │
          │    │    Conv(s=2) → 20×20         │
          │    │    + Concat(P5)              │
          │    │    + C3k2 → P5_fused         │
          │    │                              │
          └────┘                              │
                                              │
         P2_feat   P3_fused  P4_fused  P5_fused
         160×160    80×80     40×40     20×20
```

---

## 🎯 Detection Heads — 4-Scale (Proposed vs Baseline)

```
┌─────────────────────────────────────────────────────────────────┐
│              STANDARD YOLO26 (Baseline)                         │
│                                                                 │
│         P3/8        P4/16       P5/32                           │
│        80×80        40×40       20×20                           │
│          │            │           │                             │
│       [Head]       [Head]      [Head]                           │
│     16-32px       32-64px     64-128px                          │
│                                                                 │
│   ❌ 4-16px tiny face miss হয়                                   │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│           AERIFFACE-YOLO26 (Proposed) ★                         │
│                                                                 │
│   P2/4 ★      P3/8        P4/16       P5/32                     │
│  160×160      80×80       40×40       20×20                     │
│     │           │           │           │                       │
│  [Head]      [Head]      [Head]      [Head]                     │
│  4-16px     16-32px     32-64px    64-128px                     │
│                                                                 │
│   ✅ Drone এর tiny face (4-16px) ধরতে পারে                      │
└─────────────────────────────────────────────────────────────────┘

Face Size Coverage:
  P2 Head → ████░░░░░░  4–16px   (Drone altitude: 80–120m)
  P3 Head → ░░░████░░░  16–32px  (Drone altitude: 40–80m)
  P4 Head → ░░░░░████░  32–64px  (Drone altitude: 20–40m)
  P5 Head → ░░░░░░░███  64–128px (Drone altitude: 10–20m)
```

---

## 📐 Layer-by-Layer Summary Table

| Layer | Module | Input Size | Output Size | Channels | Role |
|-------|--------|-----------|-------------|----------|------|
| 0 | Conv | 640×640 | 320×320 | 64 | Stem |
| 1 | Conv | 320×320 | 160×160 | 128 | P2 ★ |
| 2 | C3k2 ×3 | 160×160 | 160×160 | 256 | P2 features |
| 3 | Conv | 160×160 | 80×80 | 256 | P3 downsample |
| 4 | C3k2 ×6 | 80×80 | 80×80 | 512 | P3 features |
| 5 | Conv | 80×80 | 40×40 | 512 | P4 downsample |
| 6 | C3k2 ×6 | 40×40 | 40×40 | 512 | P4 features |
| 7 | Conv | 40×40 | 20×20 | 1024 | P5 downsample |
| 8 | C3k2 ×3 | 20×20 | 20×20 | 1024 | P5 features |
| 9 | SPPF | 20×20 | 20×20 | 1024 | Multi-scale pool |
| 10 | C2PSA ×3 | 20×20 | 20×20 | 1024 | **Attention** ★ |
| 11 | Upsample | 20×20 | 40×40 | 1024 | Top-down |
| 12 | Concat | 40×40 | 40×40 | 1536 | P4 merge |
| 13 | C3k2 ×3 | 40×40 | 40×40 | 512 | P4 neck |
| 14 | Upsample | 40×40 | 80×80 | 512 | Top-down |
| 15 | Concat | 80×80 | 80×80 | 1024 | P3 merge |
| 16 | C3k2 ×3 | 80×80 | 80×80 | 256 | P3 neck |
| 17 | Upsample | 80×80 | 160×160 | 256 | **Top-down ★ NEW** |
| 18 | Concat | 160×160 | 160×160 | 512 | P2 merge |
| 19 | C3k2 ×2 | 160×160 | 160×160 | 128 | **P2 neck ★ NEW** |
| 20 | Conv | 160×160 | 80×80 | 128 | Bottom-up |
| 21 | Concat | 80×80 | 80×80 | 384 | P3 fuse |
| 22 | C3k2 ×3 | 80×80 | 80×80 | 256 | P3 fused |
| 23 | Conv | 80×80 | 40×40 | 256 | Bottom-up |
| 24 | Concat | 40×40 | 40×40 | 768 | P4 fuse |
| 25 | C3k2 ×3 | 40×40 | 40×40 | 512 | P4 fused |
| 26 | Conv | 40×40 | 20×20 | 512 | Bottom-up |
| 27 | Concat | 20×20 | 20×20 | 1536 | P5 fuse |
| 28 | C3k2 ×3 | 20×20 | 20×20 | 1024 | P5 fused |
| **29** | **Detect** | **4 scales** | — | — | **AeriFace Output** |

---

## 🆚 AeriFace-YOLO26 vs Standard YOLO26

```
Feature                  YOLO26 (Baseline)    AeriFace-YOLO26 (Proposed)
─────────────────────────────────────────────────────────────────────────
Detection Heads          3 (P3/P4/P5)         4 (P2/P3/P4/P5) ★
Tiny Face (4-16px)       ❌ Miss               ✅ Detect
Attention Module         C2PSA (standard)     C2PSA (overhead tuned) ★
Neck                     FPN                  BiFPN-style ★
Min Detectable Face      ~16px                ~4px ★
Training Data            General              Drone-specific DAA ★
SR Preprocessing         ❌                   ✅ SRGI pipeline ★
Parameters (nano)        ~2.5M                ~3.1M (+0.6M for P2)
FPS (GPU, 640px)         ~100                 ~90 (slight overhead)
─────────────────────────────────────────────────────────────────────────
★ = AeriFace contribution
```

---

## 📊 Dataset Used

```
┌──────────────────────────────────────────────────────────────┐
│                  TRAINING DATA                               │
│                                                              │
│  ┌─────────────────┐  ┌──────────────┐  ┌───────────────┐  │
│  │  WIDER_Face     │  │ AreoFace-RU  │  │  Real_world   │  │
│  │  25,759 train   │  │  1,048 train │  │  758 → train  │  │
│  │  Diverse scenes │  │  Drone/aerial│  │  Ground level │  │
│  └─────────────────┘  └──────────────┘  └───────────────┘  │
│                                                              │
│  Total Train: ~27,565 images                                 │
│  Total Val  : ~6,993  images                                 │
│  Total Test : ~1,659  images                                 │
└──────────────────────────────────────────────────────────────┘
```

---

## 🔑 Key Innovations Summary

```
1. P2 Tiny Detection Head
   └─ 160×160 feature map → 4–16px face detection
   └─ Drone altitude 80–120m এ কাজ করে

2. Drone-Adaptive Augmentation (DAA)
   └─ Motion blur, altitude scale, overhead perspective
   └─ Fog, shadow, ISO noise simulation

3. SR-Guided Inference (SRGI)
   └─ Face region only SR → speed + accuracy balance
   └─ Real-ESRGAN 2×/4× upscale

4. BiFPN-style Neck
   └─ Better small object feature fusion
   └─ Bidirectional cross-scale connections

5. ByteTrack Integration
   └─ Video tracking with persistent face IDs
   └─ Drone surveillance এ unique person count
```

---

*AeriFace-YOLO26 © 2026 — Sujan*  
*First YOLO26-based overhead face detection framework*
