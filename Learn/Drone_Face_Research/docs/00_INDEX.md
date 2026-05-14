# 📚 Documentation Index
## Drone-Based Tiny Face Detection Research

**Project:** FaceDrone26 (YOLO26 + P2 Head + CBAM + BiFPN + Wise-IoU)  
**Researcher:** Sujan  
**Year:** 2026  
**Status:** 🔄 Training Phase

---

## 📖 Documentation Structure

### 🎯 **START HERE**

| # | Document | Purpose | Read Time |
|---|----------|---------|-----------|
| 1 | **[README.md](README.md)** | Project overview & quick start | 5 min |
| 2 | **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** | Commands & troubleshooting | 3 min |

---

### 📊 **RESEARCH DOCUMENTATION**

#### Phase 1: Understanding the Problem
| # | Document | Content |
|---|----------|---------|
| 3 | **[01_research_overview.md](01_research_overview.md)** | Problem statement, motivation, objectives |
| 4 | **[02_literature_review.md](02_literature_review.md)** | Related work, SOTA comparison |
| 5 | **[03_dataset_analysis.md](03_dataset_analysis.md)** | WIDER Face + AreoFace-RU analysis |

#### Phase 2: Proposed Solution
| # | Document | Content |
|---|----------|---------|
| 6 | **[04_architecture.md](04_architecture.md)** | FaceDrone26 architecture details |
| 7 | **[05_ablation_study.md](05_ablation_study.md)** | 6 experiments design & rationale |
| 8 | **[06_training_strategy.md](06_training_strategy.md)** | Hyperparameters, augmentation, loss |

#### Phase 3: Implementation
| # | Document | Content |
|---|----------|---------|
| 9 | **[07_implementation_guide.md](07_implementation_guide.md)** | Code structure, notebooks |
| 10 | **[08_training_workflow.md](08_training_workflow.md)** | Step-by-step training process |
| 11 | **[09_resume_system.md](09_resume_system.md)** | Auto-resume mechanism |

#### Phase 4: Results & Analysis
| # | Document | Content |
|---|----------|---------|
| 12 | **[10_results_analysis.md](10_results_analysis.md)** | Metrics, comparisons, visualizations |
| 13 | **[11_error_analysis.md](11_error_analysis.md)** | Failure cases, limitations |
| 14 | **[12_future_work.md](12_future_work.md)** | Improvements, extensions |

---

### 🛠️ **TECHNICAL GUIDES**

| # | Document | Purpose |
|---|----------|---------|
| 15 | **[troubleshooting.md](troubleshooting.md)** | Common errors & solutions |
| 16 | **[gpu_optimization.md](gpu_optimization.md)** | Memory management, batch tuning |
| 17 | **[config_reference.md](config_reference.md)** | config.yaml detailed explanation |

---

### 📝 **PAPER PREPARATION**

| # | Document | Purpose |
|---|----------|---------|
| 18 | **[paper_outline.md](paper_outline.md)** | IEEE paper structure |
| 19 | **[figures_tables.md](figures_tables.md)** | All figures & tables for paper |
| 20 | **[results_summary.md](results_summary.md)** | Final results compilation |

---

## 🗂️ Folder Organization

```
docs/
│
├── 📌 START HERE
│   ├── 00_INDEX.md                    ← This file
│   ├── README.md                      ← Project overview
│   └── QUICK_REFERENCE.md             ← Quick commands
│
├── 📊 RESEARCH (Phase 1-4)
│   ├── 01_research_overview.md        ← Problem & objectives
│   ├── 02_literature_review.md        ← Related work
│   ├── 03_dataset_analysis.md         ← Dataset details
│   ├── 04_architecture.md             ← Model architecture
│   ├── 05_ablation_study.md           ← Experiments design
│   ├── 06_training_strategy.md        ← Training details
│   ├── 07_implementation_guide.md     ← Code guide
│   ├── 08_training_workflow.md        ← Training steps
│   ├── 09_resume_system.md            ← Resume mechanism
│   ├── 10_results_analysis.md         ← Results & metrics
│   ├── 11_error_analysis.md           ← Failure analysis
│   └── 12_future_work.md              ← Future directions
│
├── 🛠️ TECHNICAL
│   ├── troubleshooting.md             ← Error solutions
│   ├── gpu_optimization.md            ← GPU tuning
│   └── config_reference.md            ← Config details
│
├── 📝 PAPER
│   ├── paper_outline.md               ← Paper structure
│   ├── figures_tables.md              ← Figures & tables
│   └── results_summary.md             ← Final results
│
└── 🗄️ ARCHIVE (Old files)
    ├── COMPLETE_RESEARCH_GUIDE.md     ← Old comprehensive guide
    ├── FULL_RESEARCH_WORKFLOW.md      ← Old workflow
    ├── RESUME_WORKFLOW.md             ← Old resume guide
    └── architecture_diagram.md        ← Old architecture
```

---

## 🎯 Reading Path by Role

### 👨‍🔬 **For Researcher (You)**
1. Start: `README.md` → `QUICK_REFERENCE.md`
2. Research: `01` → `02` → `03` → `04` → `05` → `06`
3. Implementation: `07` → `08` → `09`
4. Results: `10` → `11` → `12`
5. Paper: `paper_outline.md` → `figures_tables.md`

### 👨‍💻 **For Developer**
1. `07_implementation_guide.md`
2. `08_training_workflow.md`
3. `config_reference.md`
4. `troubleshooting.md`

### 👨‍🏫 **For Supervisor/Reviewer**
1. `01_research_overview.md`
2. `04_architecture.md`
3. `05_ablation_study.md`
4. `10_results_analysis.md`

### 📄 **For Paper Writing**
1. `paper_outline.md`
2. `10_results_analysis.md`
3. `figures_tables.md`
4. `results_summary.md`

---

## 🔄 Current Status

| Phase | Status | Documents |
|-------|--------|-----------|
| **Problem Definition** | ✅ Complete | 01, 02, 03 |
| **Solution Design** | ✅ Complete | 04, 05, 06 |
| **Implementation** | ✅ Complete | 07, 08, 09 |
| **Training** | 🔄 **In Progress** | Exp1 done, Exp2 running |
| **Results** | ⏳ Pending | 10, 11, 12 |
| **Paper** | ⏳ Pending | paper_outline, figures |

---

## 📊 Quick Stats

- **Total Documents:** 20 core + 4 archived
- **Research Docs:** 12 files
- **Technical Guides:** 3 files
- **Paper Prep:** 3 files
- **Total Pages:** ~150 pages (estimated)

---

## 🚀 Quick Actions

### Start Training
```bash
# Open: train_ablation_v2.ipynb
# Run All → Training starts
```

### Check Progress
```bash
# See: 08_training_workflow.md
# Monitor: GPU, epochs, mAP
```

### Troubleshoot
```bash
# See: troubleshooting.md
# Common: OOM, CUDA errors
```

### Write Paper
```bash
# See: paper_outline.md
# Collect: results, figures, tables
```

---

## 📞 Need Help?

| Issue | Document |
|-------|----------|
| Training error | `troubleshooting.md` |
| GPU memory | `gpu_optimization.md` |
| Config change | `config_reference.md` |
| Resume failed | `09_resume_system.md` |
| Results analysis | `10_results_analysis.md` |

---

## 🎓 Research Timeline

```
Week 1-2:  ✅ Literature review, dataset prep
Week 3-4:  ✅ Architecture design, ablation plan
Week 5-6:  ✅ Implementation, debugging
Week 7-8:  🔄 Training (current)
Week 9-10: ⏳ Results analysis, error analysis
Week 11-12: ⏳ Paper writing, submission
```

---

**Last Updated:** May 12, 2026  
**Next Update:** After Exp2 completes

---

**🎯 Start with [README.md](README.md) for project overview!**
