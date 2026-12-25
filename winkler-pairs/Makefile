PYTHON ?= python3
.PHONY: verify paper

verify:
	$(PYTHON) -O winkler_proof.py
	$(PYTHON) -O audit.py

paper:
	pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex
	pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex
