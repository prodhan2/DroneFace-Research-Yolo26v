# 📊 Research Paper Figures

এই folder এ আপনার research paper এর সব figures আছে।

## Generated Figures

### 1. ablation_study.png
**Description:** Architectural component ablation study  
**Shows:** Vanilla, +P2 Head, +CBAM, +BiFPN, +WiseIoU performance  
**Key Result:** CBAM provides +11.6% improvement  
**Used in:** Section 4.2 (Ablation Study Results)

---

### 2. performance_comparison.png
**Description:** Complete performance comparison of all experiments  
**Shows:** Precision, Recall, mAP@50 for all 5 models  
**Models:** Exp1_Vanilla, Exp2_P2Head, Exp3_CBAM, AreoFace, Combined  
**Used in:** Section 4 (Experiments and Results)

---

### 3. dataset_comparison.png
**Description:** Impact of dataset size and combination  
**Shows:** AreoFace (1K), WIDER (16K), Combined (3K) performance  
**Key Result:** Combined dataset achieves 81.83% mAP@50  
**Improvement:** +42.22% over AreoFace baseline  
**Used in:** Section 4.3 (Dataset Combination Results)

---

### 4. domain_adaptation.png
**Description:** Domain adaptation strategy comparison  
**Shows:** Source model, Fine-tuning, Training from Scratch  
**Key Result:** Scratch training +8.68% better than fine-tuning  
**Used in:** Section 4.2 (Domain Adaptation Results)

---

### 5. final_comparison.png
**Description:** Final comparison of all major models  
**Shows:** Exp1_Vanilla, Exp3_CBAM, AreoFace, Combined (Best)  
**Highlights:** Combined model as best performer (81.83%)  
**Used in:** Section 4.4 (Final Model Performance)

---

### 6. metrics_radar.png
**Description:** Radar chart showing all performance metrics  
**Shows:** mAP@50, mAP@50-95, Precision, Recall, Speed  
**Compares:** Combined model vs Baseline  
**Used in:** Section 4 or Discussion

---

### 7. improvement_summary.png
**Description:** Breakdown of improvements from different strategies  
**Shows:** 
- Left: Architectural improvements (Baseline → +P2 → +CBAM)
- Right: Dataset strategy impact (Baseline → AreoFace → Combined)
**Key Insight:** Dataset strategy (+37.7%) > Architecture (+11.6%)  
**Used in:** Discussion section

---

## Figure Specifications

### Technical Details:
- **Format:** PNG
- **Resolution:** 300 DPI (publication quality)
- **Color:** Full color
- **Font:** Serif (matching paper)
- **Size:** Optimized for IEEE conference format

### Generation:
All figures are generated from actual research data using:
```bash
python3 generate_figures.py
```

---

## Adding Your Own Figures

### Method 1: Manual Addition
1. Copy your image to this folder
2. Use PNG, JPG, or PDF format
3. High resolution (300 DPI recommended)
4. No spaces in filename

### Method 2: Python Script
Edit `generate_figures.py` and add your custom function:

```python
def generate_my_figure():
    """Your custom figure"""
    import matplotlib.pyplot as plt
    
    # Your plotting code here
    plt.figure(figsize=(8, 5))
    # ... your plot ...
    
    plt.savefig(FIGURES_DIR / "my_figure.png", dpi=300, bbox_inches='tight')
    plt.close()
```

---

## Using Figures in LaTeX

### Single Figure:
```latex
\begin{figure}[htbp]
\centerline{\includegraphics[width=0.48\textwidth]{figures/ablation_study.png}}
\caption{Ablation study results showing architectural component contributions.}
\label{fig:ablation}
\end{figure}
```

### Two-Column Figure:
```latex
\begin{figure*}[htbp]
\centerline{\includegraphics[width=0.9\textwidth]{figures/performance_comparison.png}}
\caption{Performance comparison across all experiments.}
\label{fig:performance}
\end{figure*}
```

### Multiple Subfigures:
```latex
\begin{figure*}[htbp]
\centering
\begin{subfigure}{0.48\textwidth}
    \includegraphics[width=\textwidth]{figures/ablation_study.png}
    \caption{Ablation study}
\end{subfigure}
\hfill
\begin{subfigure}{0.48\textwidth}
    \includegraphics[width=\textwidth]{figures/dataset_comparison.png}
    \caption{Dataset comparison}
\end{subfigure}
\caption{Experimental results}
\label{fig:results}
\end{figure*}
```

---

## Figure Quality Checklist

Before submission, ensure:
- ✅ All figures are high resolution (300 DPI)
- ✅ Text is readable when printed
- ✅ Colors are distinguishable (consider colorblind-friendly)
- ✅ Axes are labeled clearly
- ✅ Legends are included where needed
- ✅ File sizes are reasonable (<1 MB each)
- ✅ Figures match paper narrative

---

## Regenerating Figures

If you need to regenerate all figures:

```bash
cd "/home/cse/Music/Sujan Yolo Reseach/paper"
python3 generate_figures.py
```

This will:
1. Create/update all 7 figures
2. Use your actual research data
3. Save in publication quality (300 DPI)
4. Overwrite existing figures

---

## Figure Data Sources

All figures use actual data from your research:

- **Ablation Study:** WIDER Face experiments (Exp1-5)
- **Performance Comparison:** All 5 models (Vanilla, P2Head, CBAM, AreoFace, Combined)
- **Dataset Comparison:** AreoFace (1,048), WIDER (16,106), Combined (2,978)
- **Domain Adaptation:** Fine-tuning vs Scratch results
- **Final Comparison:** Best models from each experiment
- **Metrics Radar:** Combined model vs Baseline
- **Improvement Summary:** Architectural vs Dataset improvements

---

**Generated:** ১৬ মে, ২০২৬  
**Status:** ✅ All figures ready  
**Quality:** Publication-ready (300 DPI)
