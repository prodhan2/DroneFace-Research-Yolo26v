# 🚀 Quick Start Guide - Research Paper System

## 📋 সংক্ষিপ্ত পরিচিতি

এই সিস্টেম দিয়ে আপনি সহজেই:
1. ✍️ LaTeX ফরম্যাটে research paper লিখতে পারবেন
2. 📊 Figure/chart automatically generate করতে পারবেন
3. 📄 PDF output পেতে পারবেন

---

## 🎯 Step-by-Step Guide

### Step 1: LaTeX Install করুন (যদি না থাকে)

```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install texlive-full

# অথবা minimal installation
sudo apt-get install texlive-latex-base texlive-latex-extra texlive-fonts-recommended texlive-publishers
```

### Step 2: Python Dependencies Install করুন

```bash
# Paper directory তে যান
cd paper

# Virtual environment তৈরি করুন (optional but recommended)
python3 -m venv venv
source venv/bin/activate

# Dependencies install করুন
pip install matplotlib numpy
```

### Step 3: Figure Generate করুন

```bash
# Python script run করুন
python3 generate_figures.py
```

এটি automatically এই figures তৈরি করবে:
- ✅ training_curves.png
- ✅ performance_comparison.png
- ✅ confusion_matrix.png
- ✅ altitude_analysis.png
- ✅ ablation_study.png
- ✅ inference_time.png

### Step 4: Paper Edit করুন

`main.tex` file খুলুন এবং আপনার content লিখুন:

```bash
# VS Code দিয়ে
code main.tex

# অথবা যেকোনো text editor
nano main.tex
```

**গুরুত্বপূর্ণ অংশ edit করুন:**
- Title
- Author information
- Abstract
- Introduction
- Methodology
- Results (আপনার actual data দিয়ে replace করুন)
- Conclusion

### Step 5: PDF Generate করুন

```bash
# সহজ উপায়
bash compile.sh

# অথবা manual
pdflatex main.tex
pdflatex main.tex  # দ্বিতীয়বার references এর জন্য
```

### Step 6: PDF দেখুন

```bash
# Linux
xdg-open main.pdf

# অথবা file manager থেকে open করুন
```

---

## 📁 File Structure

```
paper/
├── main.tex                    # মূল paper file (এটি edit করুন)
├── compile.sh                  # PDF compilation script
├── generate_figures.py         # Figure generation script
├── references.bib              # Bibliography (optional)
├── figures/                    # Generated figures এখানে save হবে
│   ├── training_curves.png
│   ├── performance_comparison.png
│   └── ...
└── sections/                   # আলাদা sections (optional)
    └── introduction.tex
```

---

## 🎨 Custom Figure যোগ করা

### Option 1: Manual Image Add

1. আপনার image `figures/` folder এ copy করুন
2. `main.tex` এ এই code যোগ করুন:

```latex
\begin{figure}[htbp]
\centerline{\includegraphics[width=0.48\textwidth]{figures/your_image.png}}
\caption{Your caption here.}
\label{fig:your_label}
\end{figure}
```

### Option 2: Python Script Modify করে

`generate_figures.py` file edit করুন এবং নতুন function যোগ করুন:

```python
def generate_your_custom_figure():
    """Your custom figure"""
    # Your plotting code here
    plt.savefig(FIGURES_DIR / "your_figure.png", bbox_inches='tight')
```

---

## 📊 Table যোগ করা

```latex
\begin{table}[htbp]
\caption{Your Results}
\begin{center}
\begin{tabular}{|l|c|c|c|}
\hline
\textbf{Method} & \textbf{Precision} & \textbf{Recall} & \textbf{mAP} \\
\hline
Baseline & 0.72 & 0.68 & 0.70 \\
Our Method & 0.87 & 0.85 & 0.86 \\
\hline
\end{tabular}
\end{center}
\end{table}
```

---

## 🔧 Common Issues & Solutions

### Issue 1: pdflatex not found
```bash
sudo apt-get install texlive-full
```

### Issue 2: Figure not showing
- Check file path: `figures/your_image.png`
- File name এ space থাকলে remove করুন
- Supported formats: PNG, JPG, PDF

### Issue 3: Compilation error
```bash
# Log file দেখুন
cat main.log

# Clean করে আবার try করুন
rm -f *.aux *.log *.out
bash compile.sh
```

### Issue 4: References not showing
```bash
# BibTeX সহ compile করুন
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

---

## 💡 Tips & Best Practices

1. **Regular Backup**: Git ব্যবহার করুন
   ```bash
   git init
   git add .
   git commit -m "Initial paper draft"
   ```

2. **Version Control**: Different versions save করুন
   ```bash
   cp main.pdf main_v1.pdf
   ```

3. **Figure Quality**: High resolution (300 DPI) ব্যবহার করুন

4. **Consistent Style**: একই color scheme এবং font ব্যবহার করুন

5. **Incremental Compilation**: ছোট ছোট changes করে compile করুন

---

## 📚 Useful LaTeX Commands

| Command | Purpose | Example |
|---------|---------|---------|
| `\textbf{text}` | Bold | **text** |
| `\textit{text}` | Italic | *text* |
| `\cite{key}` | Citation | [1] |
| `\ref{fig:label}` | Reference | Figure 1 |
| `\section{Title}` | Section | 1. Title |
| `\subsection{Title}` | Subsection | 1.1 Title |

---

## 🎓 Learning Resources

- **Overleaf Tutorial**: https://www.overleaf.com/learn
- **LaTeX Wikibook**: https://en.wikibooks.org/wiki/LaTeX
- **IEEE Template**: https://www.ieee.org/conferences/publishing/templates.html

---

## ✅ Checklist Before Submission

- [ ] Title এবং author information correct
- [ ] Abstract লেখা হয়েছে
- [ ] All sections complete
- [ ] Figures এর caption সঠিক
- [ ] Tables এর data accurate
- [ ] References properly cited
- [ ] Spelling এবং grammar check
- [ ] PDF properly generated
- [ ] File size reasonable (<10MB)

---

## 🆘 Need Help?

যদি কোনো সমস্যা হয়:
1. `main.log` file check করুন
2. Error message carefully পড়ুন
3. Google করুন: "latex [your error message]"
4. Stack Overflow এ search করুন

---

**Happy Writing! 📝✨**
