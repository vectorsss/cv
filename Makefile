PALETTE ?= A
PALETTES := A B C D E F
ifneq ($(words $(PALETTE)),1)
$(error Choose one PALETTE from $(PALETTES))
endif
ifeq ($(filter $(PALETTES),$(PALETTE)),)
$(error Unknown PALETTE. Choose one of $(PALETTES))
endif

OUT := build/colors/$(PALETTE)
SHARED := cv-layout.sty cv-palettes.tex cv-papers.tex
PDFS := cv.pdf cv_cn.pdf cv_ru.pdf

all: $(PDFS)
cv: cv.pdf
cn: cv_cn.pdf
ru: cv_ru.pdf

# Only the default palette is published from the repository root.
$(PDFS): %.pdf: $(OUT)/%.pdf
ifeq ($(PALETTE),A)
	cp $< $@
else
	@echo "Preview: $<"
.PHONY: $(PDFS)
endif

$(OUT)/cv.pdf: ENGINE := pdflatex
$(OUT)/cv_cn.pdf $(OUT)/cv_ru.pdf: ENGINE := xelatex
$(addprefix $(OUT)/,$(PDFS)): $(OUT)/%.pdf: %.tex $(SHARED) Makefile
	@mkdir -p $(OUT)
	@echo "Building $@ with $(ENGINE)"
	@for pass in 1 2; do \
		$(ENGINE) -interaction=nonstopmode -halt-on-error -file-line-error \
			-output-directory=$(OUT) -jobname=$* \
			'\def\CVPalette{$(PALETTE)}\input{$<}' > $(OUT)/$*.console || \
			{ tail -30 $(OUT)/$*.console; exit 1; }; \
	done

palettes:
	@set -e; for p in $(PALETTES); do $(MAKE) PALETTE=$$p all; done

clean:
	rm -f *.aux *.log *.out *.toc *.lof *.lot *.bbl *.blg *.nav *.snm *.vrb *.fls *.fdb_latexmk *.synctex.gz
	rm -f build/colors/*/cv*.aux build/colors/*/cv*.log build/colors/*/cv*.out build/colors/*/cv*.console

cleanall: clean
	rm -f $(PDFS) build/colors/*/cv*.pdf

.PHONY: all cv cn ru palettes clean cleanall
