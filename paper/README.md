# Research Paper - LaTeX System

এই ফোল্ডারে আপনার research paper লেখার সম্পূর্ণ সিস্টেম রয়েছে।

## ফোল্ডার স্ট্রাকচার

```
paper/
├── main.tex              # মূল LaTeX ফাইল
├── figures/              # সব figure/image এখানে রাখুন
├── sections/             # আলাদা section ফাইল (optional)
├── references.bib        # BibTeX references (optional)
├── compile.sh            # PDF generate করার script
└── README.md             # এই ফাইল
```

## কিভাবে ব্যবহার করবেন

### 1. Figure যোগ করা

`figures/` ফোল্ডারে আপনার image গুলো রাখুন (PNG, JPG, PDF format)।

LaTeX এ figure add করার উদাহরণ:

```latex
\begin{figure}[htbp]
\centerline{\includegraphics[width=0.48\textwidth]{figures/your_image.png}}
\caption{Your caption here.}
\label{fig:your_label}
\end{figure}
```

### 2. Multiple Subfigures

```latex
\begin{figure*}[htbp]
\centering
\begin{subfigure}{0.32\textwidth}
    \includegraphics[width=\textwidth]{figures/image1.png}
    \caption{Caption 1}
\end{subfigure}
\hfill
\begin{subfigure}{0.32\textwidth}
    \includegraphics[width=\textwidth]{figures/image2.png}
    \caption{Caption 2}
\end{subfigure}
\caption{Overall caption}
\end{figure*}
```

### 3. Table যোগ করা

```latex
\begin{table}[htbp]
\caption{Your Table Title}
\begin{center}
\begin{tabular}{|l|c|c|}
\hline
\textbf{Column 1} & \textbf{Column 2} & \textbf{Column 3} \\
\hline
Data 1 & Data 2 & Data 3 \\
\hline
\end{tabular}
\end{center}
\end{table}
```

### 4. PDF Generate করা

#### Option 1: Script ব্যবহার করে (সহজ)
```bash
cd paper
bash compile.sh
```

#### Option 2: Manual Command
```bash
cd paper
pdflatex main.tex
pdflatex main.tex  # দ্বিতীয়বার run করুন references এর জন্য
```

#### Option 3: BibTeX সহ (যদি references.bib ব্যবহার করেন)
```bash
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

## LaTeX Installation

### Ubuntu/Debian:
```bash
sudo apt-get update
sudo apt-get install texlive-full
```

### অথবা minimal installation:
```bash
sudo apt-get install texlive-latex-base texlive-latex-extra texlive-fonts-recommended
```

## Tips

1. **Figure Quality**: High resolution PNG বা PDF format ব্যবহার করুন
2. **File Names**: Figure এর নাম space ছাড়া দিন (যেমন: `detection_result.png`)
3. **Compilation**: প্রথমবার compile করতে একটু সময় লাগতে পারে
4. **Errors**: যদি error আসে, log file (`main.log`) দেখুন

## Common LaTeX Commands

- **Bold**: `\textbf{text}`
- **Italic**: `\textit{text}`
- **Citation**: `\cite{reference_key}`
- **Reference**: `\ref{fig:label}` or `\ref{tab:label}`
- **Equation**: `\begin{equation} ... \end{equation}`

## Output

PDF file generate হবে: `main.pdf`

## Support

LaTeX সম্পর্কে আরো জানতে: https://www.overleaf.com/learn
