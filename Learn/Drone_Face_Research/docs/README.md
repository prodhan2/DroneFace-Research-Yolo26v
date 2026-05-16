# 📚 FaceDrone26 Documentation

**Project:** Drone-based Face Detection using YOLO26  
**Status:** Active Research  
**Last Updated:** May 13, 2026

---

## 📁 Documentation Structure

```
docs/
├── README.md                    ← You are here
│
├── results/                     📊 Training Results & Status
│   ├── FINAL_RESULTS.md        → Complete ablation study results
│   ├── CURRENT_STATUS.md       → Current training status
│   └── TRAINING_STATUS.md      → Detailed progress tracking
│
├── guides/                      📖 How-to Guides & Fixes
│   ├── RESUME_GUIDE.md         → Training resume detailed guide
│   ├── FINE_TUNING_GUIDE.md    → Fine-tuning on Real-world dataset
│   ├── FINE_TUNING_ERROR_FIX.md → Fix fine-tuning errors
│   ├── QUICK_FIX.md            → Quick fix reference
│   └── OOM_FIX_README.md       → GPU memory issues fix
│
├── planning/                    🎯 Research Planning
│   ├── RESEARCH_OVERVIEW_AND_FUTURE.md  → Complete roadmap
│   └── ACTION_PLAN.md          → Week-by-week action plan
│
└── archive/                     🤖 AI Techniques Archive
    ├── README.md               → Archive index
    ├── AI_TECHNIQUE_TRAINING_RESUME.md  → Resume technique
    ├── QUICK_REFERENCE.md      → Quick commands
    ├── INDEX.txt               → Text-based index
    └── ARCHIVE_SUMMARY.md      → Archive summary
```

---

## 🚀 Quick Navigation

### 📊 Want to see results?
→ [`results/FINAL_RESULTS.md`](results/FINAL_RESULTS.md)

### 🔧 Training crashed?
→ [`guides/QUICK_FIX.md`](guides/QUICK_FIX.md)

### 🎯 Fine-tuning error?
→ [`guides/FINE_TUNING_ERROR_FIX.md`](guides/FINE_TUNING_ERROR_FIX.md)

### 🎯 What to do next?
→ [`planning/ACTION_PLAN.md`](planning/ACTION_PLAN.md)

### 🤖 Learn AI techniques?
→ [`archive/README.md`](archive/README.md)

### 📈 Check current progress?
→ [`results/CURRENT_STATUS.md`](results/CURRENT_STATUS.md)

---

## 📊 Results Summary

### Best Model: **Exp3_CBAM**
- **Architecture:** YOLO26 + P2 Head + CBAM Attention
- **mAP@50:** 0.6626 (+20.2% over baseline)
- **mAP@50-95:** 0.3526 (+28.9% over baseline)

### All Experiments:

| # | Model | mAP@50 | Status |
|---|-------|--------|--------|
| 1 | Vanilla | 0.5514 | ✅ Complete |
| 2 | + P2 Head | 0.5859 | ✅ Complete |
| 3 | **+ CBAM** ⭐ | **0.6626** | ✅ Complete |
| 4 | + BiFPN | 0.6621 | ✅ Complete |
| 5 | + Wise-IoU | 0.6613 | ✅ Complete |
| 6 | Full Model | 0.6572* | ⚡ Running |

*Incomplete (59/100 epochs)

---

## 🎯 Quick Start

### If Training Crashes:
```bash
# Step 1: Fix
python3 fix_all_experiments.py

# Step 2: Resume
# Kernel → Restart → Run All
```

### Check Status:
```bash
# Current progress
cat docs/results/CURRENT_STATUS.md

# Detailed results
cat docs/results/FINAL_RESULTS.md
```

### Next Steps:
```bash
# See action plan
cat docs/planning/ACTION_PLAN.md

# See full roadmap
cat docs/planning/RESEARCH_OVERVIEW_AND_FUTURE.md
```

---

## 📖 Documentation by Topic

### 🔬 Research & Results

#### [FINAL_RESULTS.md](results/FINAL_RESULTS.md)
- Complete ablation study results
- Performance analysis
- Component impact analysis
- Best model recommendation
- **Read this for:** Paper writing, results comparison

#### [CURRENT_STATUS.md](results/CURRENT_STATUS.md)
- Current training status
- What happened (crash/fix)
- Next immediate steps
- **Read this for:** Quick status check

#### [TRAINING_STATUS.md](results/TRAINING_STATUS.md)
- Detailed progress tracking
- All experiments status
- File structure
- Technical details
- **Read this for:** Detailed monitoring

---

### 📖 Guides & Troubleshooting

#### [RESUME_GUIDE.md](guides/RESUME_GUIDE.md)
- Why training restarts from epoch 1
- How to fix resume issues
- Detailed explanation
- Prevention tips
- **Read this for:** Understanding resume system

#### [QUICK_FIX.md](guides/QUICK_FIX.md)
- Quick fix commands
- Emergency procedures
- Status check commands
- **Read this for:** Fast problem solving

#### [OOM_FIX_README.md](guides/OOM_FIX_README.md)
- GPU out of memory fixes
- Batch size adjustment
- Memory optimization
- **Read this for:** GPU memory issues

---

### 🎯 Planning & Future Work

#### [RESEARCH_OVERVIEW_AND_FUTURE.md](planning/RESEARCH_OVERVIEW_AND_FUTURE.md)
- Complete research overview
- Current findings
- Future improvements (Phase 1-4)
- Expected performance roadmap
- Learning resources
- **Read this for:** Long-term planning

#### [ACTION_PLAN.md](planning/ACTION_PLAN.md)
- Week-by-week tasks
- Detailed implementation steps
- Priority ranking
- Budget planning
- Success criteria
- **Read this for:** Immediate next steps

---

### 🤖 AI Techniques Archive

#### [AI_TECHNIQUE_TRAINING_RESUME.md](archive/AI_TECHNIQUE_TRAINING_RESUME.md)
- Smart training resume system
- Problem → Solution → Implementation
- Complete technique documentation
- বাংলায় লেখা
- **Read this for:** Learning the technique

#### [QUICK_REFERENCE.md](archive/QUICK_REFERENCE.md)
- Quick commands
- Emergency fixes
- Common tasks
- **Read this for:** Fast reference

---

## 🔍 Find What You Need

### By Situation:

| Situation | Document |
|-----------|----------|
| 🔥 Training crashed! | [`guides/QUICK_FIX.md`](guides/QUICK_FIX.md) |
| 📊 Need results for paper | [`results/FINAL_RESULTS.md`](results/FINAL_RESULTS.md) |
| 🎯 What to do next? | [`planning/ACTION_PLAN.md`](planning/ACTION_PLAN.md) |
| 🤔 How to improve? | [`planning/RESEARCH_OVERVIEW_AND_FUTURE.md`](planning/RESEARCH_OVERVIEW_AND_FUTURE.md) |
| 💾 GPU out of memory | [`guides/OOM_FIX_README.md`](guides/OOM_FIX_README.md) |
| 🔄 Resume not working | [`guides/RESUME_GUIDE.md`](guides/RESUME_GUIDE.md) |
| 📈 Check progress | [`results/CURRENT_STATUS.md`](results/CURRENT_STATUS.md) |
| 🎓 Learn techniques | [`archive/README.md`](archive/README.md) |

### By Goal:

| Goal | Document |
|------|----------|
| Write paper | [`results/FINAL_RESULTS.md`](results/FINAL_RESULTS.md) |
| Improve model | [`planning/RESEARCH_OVERVIEW_AND_FUTURE.md`](planning/RESEARCH_OVERVIEW_AND_FUTURE.md) |
| Fix problems | [`guides/`](guides/) |
| Plan work | [`planning/ACTION_PLAN.md`](planning/ACTION_PLAN.md) |
| Learn AI | [`archive/`](archive/) |

---

## 📝 File Descriptions

### Results (docs/results/)

**FINAL_RESULTS.md** (5.7 KB)
- Ablation study complete results
- Performance comparison
- Best model analysis
- Recommendations

**CURRENT_STATUS.md** (4.2 KB)
- Latest training status
- Recent fixes applied
- Immediate next steps

**TRAINING_STATUS.md** (5.7 KB)
- Detailed progress tracking
- File structure
- Technical details

### Guides (docs/guides/)

**RESUME_GUIDE.md** (5.0 KB)
- Training resume detailed guide
- Problem explanation
- Solution steps
- Prevention tips

**QUICK_FIX.md** (1.6 KB)
- Quick fix reference
- Emergency commands
- Fast solutions

**OOM_FIX_README.md** (2.5 KB)
- GPU memory fixes
- Batch size tuning
- Optimization tips

### Planning (docs/planning/)

**RESEARCH_OVERVIEW_AND_FUTURE.md** (18 KB)
- Complete research roadmap
- Phase 1-4 improvements
- Expected results
- Learning resources

**ACTION_PLAN.md** (12 KB)
- Week-by-week tasks
- Detailed steps
- Priority ranking
- Budget planning

### Archive (docs/archive/)

**AI_TECHNIQUE_TRAINING_RESUME.md** (13 KB)
- Smart resume technique
- Complete documentation
- বাংলায় লেখা

**README.md** (2.9 KB)
- Archive index
- Technique list

**QUICK_REFERENCE.md** (2 KB)
- Quick commands
- Emergency fixes

---

## 🎯 Recommended Reading Order

### For New Users:
1. [`README.md`](README.md) ← Start here
2. [`results/FINAL_RESULTS.md`](results/FINAL_RESULTS.md)
3. [`planning/ACTION_PLAN.md`](planning/ACTION_PLAN.md)

### For Troubleshooting:
1. [`guides/QUICK_FIX.md`](guides/QUICK_FIX.md)
2. [`guides/RESUME_GUIDE.md`](guides/RESUME_GUIDE.md)
3. [`archive/QUICK_REFERENCE.md`](archive/QUICK_REFERENCE.md)

### For Research Planning:
1. [`results/FINAL_RESULTS.md`](results/FINAL_RESULTS.md)
2. [`planning/RESEARCH_OVERVIEW_AND_FUTURE.md`](planning/RESEARCH_OVERVIEW_AND_FUTURE.md)
3. [`planning/ACTION_PLAN.md`](planning/ACTION_PLAN.md)

### For Learning:
1. [`archive/README.md`](archive/README.md)
2. [`archive/AI_TECHNIQUE_TRAINING_RESUME.md`](archive/AI_TECHNIQUE_TRAINING_RESUME.md)
3. [`guides/RESUME_GUIDE.md`](guides/RESUME_GUIDE.md)

---

## 📊 Statistics

- **Total Documents:** 12 files
- **Total Size:** ~77 KB
- **Languages:** বাংলা + English
- **Topics Covered:** Results, Guides, Planning, Techniques
- **Last Updated:** May 13, 2026

---

## 🔗 External Links

### Project Files:
- Training notebooks: `../train_ablation_*.ipynb`
- Fix scripts: `../fix_*.py`
- Experiments: `../experiments/`
- Results: `../runs/detect/results/ablation/`

### Resources:
- Ultralytics YOLO: https://docs.ultralytics.com
- PyTorch: https://pytorch.org
- Papers with Code: https://paperswithcode.com

---

## 💡 Tips

### Quick Commands:
```bash
# Check all docs
ls -lh docs/*/

# Search in docs
grep -r "keyword" docs/

# View specific doc
cat docs/results/FINAL_RESULTS.md
```

### Navigation:
```bash
# Go to docs
cd docs/

# List by category
ls results/
ls guides/
ls planning/
ls archive/
```

---

## 🆘 Need Help?

### Common Questions:

**Q: Training crashed, what to do?**  
A: See [`guides/QUICK_FIX.md`](guides/QUICK_FIX.md)

**Q: How to improve results?**  
A: See [`planning/RESEARCH_OVERVIEW_AND_FUTURE.md`](planning/RESEARCH_OVERVIEW_AND_FUTURE.md)

**Q: What are the current results?**  
A: See [`results/FINAL_RESULTS.md`](results/FINAL_RESULTS.md)

**Q: What should I do next?**  
A: See [`planning/ACTION_PLAN.md`](planning/ACTION_PLAN.md)

---

**Happy Researching! 🚀**

---

**Maintained by:** Research Team  
**Project:** FaceDrone26  
**Status:** Active Development
