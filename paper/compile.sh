#!/bin/bash

# LaTeX Paper Compilation Script
# এই script টি আপনার LaTeX paper কে PDF এ convert করবে

echo "=========================================="
echo "  LaTeX Paper Compilation Started"
echo "=========================================="
echo ""

# Check if pdflatex is installed
if ! command -v pdflatex &> /dev/null
then
    echo "❌ Error: pdflatex is not installed!"
    echo ""
    echo "Please install LaTeX:"
    echo "  Ubuntu/Debian: sudo apt-get install texlive-full"
    echo "  Or minimal:    sudo apt-get install texlive-latex-base texlive-latex-extra"
    exit 1
fi

# Main LaTeX file
MAIN_FILE="main.tex"

if [ ! -f "$MAIN_FILE" ]; then
    echo "❌ Error: $MAIN_FILE not found!"
    exit 1
fi

echo "📄 Compiling $MAIN_FILE..."
echo ""

# First compilation
echo "🔄 First pass..."
pdflatex -interaction=nonstopmode "$MAIN_FILE" > /dev/null 2>&1

if [ $? -ne 0 ]; then
    echo "❌ Compilation failed! Check the log file for errors."
    pdflatex -interaction=nonstopmode "$MAIN_FILE"
    exit 1
fi

# Check if .bib file exists and run bibtex
if [ -f "references.bib" ]; then
    echo "📚 Processing bibliography..."
    bibtex main > /dev/null 2>&1
fi

# Second compilation (for references)
echo "🔄 Second pass..."
pdflatex -interaction=nonstopmode "$MAIN_FILE" > /dev/null 2>&1

# Third compilation (to resolve all references)
echo "🔄 Final pass..."
pdflatex -interaction=nonstopmode "$MAIN_FILE" > /dev/null 2>&1

# Check if PDF was generated
if [ -f "main.pdf" ]; then
    echo ""
    echo "=========================================="
    echo "  ✅ Compilation Successful!"
    echo "=========================================="
    echo ""
    echo "📄 PDF generated: main.pdf"
    echo "📊 File size: $(du -h main.pdf | cut -f1)"
    echo ""
    
    # Clean up auxiliary files
    echo "🧹 Cleaning up auxiliary files..."
    rm -f *.aux *.log *.out *.toc *.lof *.lot *.bbl *.blg *.synctex.gz
    
    echo ""
    echo "✨ Done! You can now open main.pdf"
else
    echo ""
    echo "❌ Error: PDF generation failed!"
    echo "Check main.log for detailed error messages."
    exit 1
fi
