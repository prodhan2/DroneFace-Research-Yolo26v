# 🔄 Research Paper Workflow

## 📊 Complete Workflow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    Research Paper System                     │
│                  (Learn folder এর বাইরে)                    │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │   Step 1: Install Dependencies          │
        │   • sudo apt-get install texlive-full   │
        │   • pip install matplotlib numpy        │
        └─────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │   Step 2: Generate Figures              │
        │   • python3 generate_figures.py         │
        │   • Creates 6 sample figures            │
        └─────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │   Step 3: Edit Paper Content            │
        │   • Edit main.tex                       │
        │   • Add your research content           │
        │   • Customize figures                   │
        └─────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │   Step 4: Compile to PDF                │
        │   • bash compile.sh (or make)           │
        │   • Generates main.pdf                  │
        └─────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │   Step 5: Review & Iterate              │
        │   • Open main.pdf                       │
        │   • Make changes                        │
        │   • Recompile                           │
        └─────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │   Step 6: Final Submission              │
        │   • Check all sections                  │
        │   • Verify figures                      │
        │   • Submit main.pdf                     │
        └─────────────────────────────────────────┘
```

---

## 🎯 Detailed Workflow

### Phase 1: Setup (একবার করতে হবে)

```bash
# 1. LaTeX install
sudo apt-get update
sudo apt-get install texlive-full

# 2. Python libraries
pip install matplotlib numpy

# 3. Verify installation
make check
```

**Output:**
```
✅ pdflatex installed
✅ bibtex installed
✅ python3 installed
✅ matplotlib installed
✅ numpy installed
```

---

### Phase 2: Content Creation (মূল কাজ)

#### 2.1 Generate Figures

```bash
cd "/home/cse/Music/Sujan Yolo Reseach/paper"
python3 generate_figures.py
```

**Generated Figures:**
- `training_curves.png` - Training/validation loss
- `performance_comparison.png` - Method comparison
- `confusion_matrix.png` - Classification results
- `altitude_analysis.png` - Altitude vs accuracy
- `ablation_study.png` - Component contribution
- `inference_time.png` - Speed comparison

#### 2.2 Edit Paper

```bash
# Open main.tex
code main.tex
# or
nano main.tex
```

**Edit these sections:**

1. **Title** (Line ~13)
```latex
\title{Your Paper Title Here}
```

2. **Authors** (Line ~17)
```latex
\author{\IEEEauthorblockN{Your Name}
\IEEEauthorblockA{\textit{Your Department} \\
\textit{Your University}\\
City, Country \\
your.email@example.com}
}
```

3. **Abstract** (Line ~26)
```latex
\begin{abstract}
Write your abstract here (150-250 words)...
\end{abstract}
```

4. **Keywords** (Line ~30)
```latex
\begin{IEEEkeywords}
Your, Keywords, Here
\end{IEEEkeywords}
```

5. **Content Sections**
- Introduction
- Related Work
- Methodology
- Experiments
- Results
- Discussion
- Conclusion

#### 2.3 Add Your Figures

**Option A: Use generated figures**
```latex
\begin{figure}[htbp]
\centerline{\includegraphics[width=0.48\textwidth]{figures/training_curves.png}}
\caption{Training and validation curves.}
\label{fig:training}
\end{figure}
```

**Option B: Add custom figures**
1. Copy your image to `figures/` folder
2. Add in LaTeX:
```latex
\begin{figure}[htbp]
\centerline{\includegraphics[width=0.48\textwidth]{figures/your_image.png}}
\caption{Your caption.}
\label{fig:your_label}
\end{figure}
```

#### 2.4 Add Tables

```latex
\begin{table}[htbp]
\caption{Your Results}
\begin{center}
\begin{tabular}{|l|c|c|c|}
\hline
\textbf{Method} & \textbf{Metric1} & \textbf{Metric2} & \textbf{Metric3} \\
\hline
Method 1 & 0.85 & 0.82 & 0.83 \\
Method 2 & 0.87 & 0.85 & 0.86 \\
\hline
\end{tabular}
\label{tab:results}
\end{center}
\end{table}
```

---

### Phase 3: Compilation

#### Quick Compile
```bash
make
# or
bash compile.sh
```

#### With Bibliography
```bash
make compile-bib
```

#### Manual Compile
```bash
pdflatex main.tex
pdflatex main.tex  # Second pass for references
```

**Compilation Process:**
```
main.tex → pdflatex → main.aux
                   ↓
              main.pdf (first pass)
                   ↓
         pdflatex (second pass)
                   ↓
              main.pdf (final)
```

---

### Phase 4: Review & Iterate

```bash
# View PDF
make view
# or
xdg-open main.pdf
```

**Review Checklist:**
- [ ] Title correct
- [ ] Authors correct
- [ ] Abstract complete
- [ ] All sections written
- [ ] Figures showing correctly
- [ ] Figure captions clear
- [ ] Tables formatted properly
- [ ] References cited
- [ ] No compilation errors
- [ ] Page limit met

**If changes needed:**
1. Edit `main.tex`
2. Run `make quick` for fast compile
3. Review again
4. Repeat until satisfied

---

### Phase 5: Customization

#### Add Your Own Data

**From CSV file:**
```python
import pandas as pd
import matplotlib.pyplot as plt

# Load your data
df = pd.read_csv('your_results.csv')

# Plot
plt.figure(figsize=(8, 5))
plt.plot(df['epoch'], df['accuracy'])
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.savefig('figures/my_accuracy.png', dpi=300, bbox_inches='tight')
```

**From YOLO training:**
```python
# Copy results from YOLO training
# runs/detect/train/results.png → figures/yolo_results.png

# Or load and customize
import cv2
img = cv2.imread('runs/detect/train/results.png')
# Process and save to figures/
```

#### Modify Figure Generation

Edit `generate_figures.py`:

```python
def generate_my_figure():
    """Your custom figure"""
    # Your data
    data = [...]
    
    # Your plot
    plt.figure(figsize=(8, 5))
    # ... plotting code ...
    
    # Save
    plt.savefig('figures/my_figure.png', dpi=300, bbox_inches='tight')
    print("  ✅ Saved: my_figure.png")

# Add to main()
def main():
    # ... existing code ...
    generate_my_figure()  # Add this line
```

---

### Phase 6: Final Preparation

#### Before Submission

```bash
# 1. Final compile
make clean
make compile-bib

# 2. Check PDF
make view

# 3. Verify file size
ls -lh main.pdf

# 4. Check page count
pdfinfo main.pdf | grep Pages
```

#### Submission Checklist

**Content:**
- [ ] Title descriptive and clear
- [ ] All authors listed with affiliations
- [ ] Abstract 150-250 words
- [ ] Keywords relevant (5-7 keywords)
- [ ] Introduction provides context
- [ ] Related work comprehensive
- [ ] Methodology clearly explained
- [ ] Experiments well-described
- [ ] Results properly presented
- [ ] Discussion insightful
- [ ] Conclusion summarizes contributions
- [ ] Future work mentioned

**Figures & Tables:**
- [ ] All figures have captions
- [ ] All figures referenced in text
- [ ] Figure quality high (300 DPI)
- [ ] All tables have captions
- [ ] All tables referenced in text
- [ ] Data in tables accurate

**References:**
- [ ] All citations in bibliography
- [ ] Bibliography formatted correctly
- [ ] No missing references
- [ ] URLs working (if any)

**Format:**
- [ ] Follows conference template
- [ ] Page limit met
- [ ] Font sizes correct
- [ ] Margins correct
- [ ] No overfull/underfull boxes
- [ ] PDF file size reasonable

**Technical:**
- [ ] No compilation errors
- [ ] No broken references
- [ ] No missing figures
- [ ] PDF opens correctly
- [ ] All fonts embedded

---

## 🔄 Iterative Workflow

```
Edit → Compile → Review → Repeat
  ↑                          ↓
  └──────────────────────────┘
```

### Quick Iteration
```bash
# Make changes to main.tex
nano main.tex

# Quick compile
make quick

# View
make view
```

### Full Iteration
```bash
# Make changes
nano main.tex

# Regenerate figures if needed
python3 generate_figures.py

# Full compile
make

# View
make view
```

---

## 📊 File Dependencies

```
main.tex
    ├── figures/
    │   ├── training_curves.png
    │   ├── performance_comparison.png
    │   └── ...
    ├── sections/
    │   └── introduction.tex (optional)
    └── references.bib (optional)
         ↓
    pdflatex
         ↓
    main.pdf
```

---

## 🎯 Common Workflows

### Workflow 1: First Time Setup
```bash
make check          # Check dependencies
make figures        # Generate sample figures
make                # Compile paper
make view           # View PDF
```

### Workflow 2: Daily Writing
```bash
code main.tex       # Edit content
make quick          # Quick compile
make view           # Review
```

### Workflow 3: Adding New Figure
```bash
# Copy image to figures/
cp ~/my_image.png figures/

# Edit main.tex to include it
nano main.tex

# Compile
make quick
```

### Workflow 4: Final Submission
```bash
make clean          # Clean old files
make compile-bib    # Full compile with bibliography
make view           # Final review
# Submit main.pdf
```

---

## 💡 Pro Tips

1. **Save Often**: Edit করার পর save করুন
2. **Compile Frequently**: ছোট changes এর পর compile করুন
3. **Version Control**: Git ব্যবহার করুন
4. **Backup**: Regular backup নিন
5. **High Quality Figures**: 300 DPI minimum
6. **Consistent Style**: একই font এবং color scheme
7. **Clear Captions**: Descriptive figure captions
8. **Proofread**: Spelling এবং grammar check

---

## 🚀 Ready to Start?

```bash
cd "/home/cse/Music/Sujan Yolo Reseach/paper"
make check
make figures
make
make view
```

**Happy Writing! 📝✨**
