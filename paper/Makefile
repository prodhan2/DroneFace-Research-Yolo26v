# Makefile for Research Paper
# সহজে paper compile এবং manage করার জন্য

.PHONY: all figures compile clean view help

# Default target
all: figures compile

# Generate all figures
figures:
	@echo "📊 Generating figures..."
	@python3 generate_figures.py

# Compile LaTeX to PDF
compile:
	@echo "📄 Compiling LaTeX paper..."
	@bash compile.sh

# Compile with bibliography
compile-bib:
	@echo "📄 Compiling with bibliography..."
	@pdflatex -interaction=nonstopmode main.tex
	@bibtex main
	@pdflatex -interaction=nonstopmode main.tex
	@pdflatex -interaction=nonstopmode main.tex
	@rm -f *.aux *.log *.out *.toc *.lof *.lot *.bbl *.blg *.synctex.gz
	@echo "✅ Done! PDF generated: main.pdf"

# Quick compile (single pass, faster)
quick:
	@echo "⚡ Quick compile..."
	@pdflatex -interaction=nonstopmode main.tex > /dev/null 2>&1
	@rm -f *.aux *.log *.out *.synctex.gz
	@echo "✅ Done!"

# Clean auxiliary files
clean:
	@echo "🧹 Cleaning auxiliary files..."
	@rm -f *.aux *.log *.out *.toc *.lof *.lot *.bbl *.blg *.synctex.gz *.fdb_latexmk *.fls
	@echo "✅ Cleaned!"

# Clean everything including PDF
clean-all: clean
	@echo "🧹 Removing PDF..."
	@rm -f main.pdf
	@rm -rf figures/*.png figures/*.pdf
	@echo "✅ All cleaned!"

# View PDF
view:
	@echo "👀 Opening PDF..."
	@xdg-open main.pdf 2>/dev/null || open main.pdf 2>/dev/null || echo "Please open main.pdf manually"

# Count words (approximate)
wordcount:
	@echo "📝 Word count (approximate):"
	@detex main.tex | wc -w

# Check LaTeX installation
check:
	@echo "🔍 Checking dependencies..."
	@command -v pdflatex >/dev/null 2>&1 && echo "✅ pdflatex installed" || echo "❌ pdflatex not found"
	@command -v bibtex >/dev/null 2>&1 && echo "✅ bibtex installed" || echo "❌ bibtex not found"
	@command -v python3 >/dev/null 2>&1 && echo "✅ python3 installed" || echo "❌ python3 not found"
	@python3 -c "import matplotlib" 2>/dev/null && echo "✅ matplotlib installed" || echo "❌ matplotlib not found"
	@python3 -c "import numpy" 2>/dev/null && echo "✅ numpy installed" || echo "❌ numpy not found"

# Help
help:
	@echo "📚 Available commands:"
	@echo ""
	@echo "  make              - Generate figures and compile paper"
	@echo "  make figures      - Generate all figures"
	@echo "  make compile      - Compile LaTeX to PDF"
	@echo "  make compile-bib  - Compile with bibliography"
	@echo "  make quick        - Quick compile (single pass)"
	@echo "  make clean        - Remove auxiliary files"
	@echo "  make clean-all    - Remove all generated files"
	@echo "  make view         - Open PDF"
	@echo "  make wordcount    - Count words"
	@echo "  make check        - Check dependencies"
	@echo "  make help         - Show this help"
	@echo ""
	@echo "📖 Quick start:"
	@echo "  1. Edit main.tex"
	@echo "  2. Run: make"
	@echo "  3. View: make view"
