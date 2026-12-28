# Local latexmk configuration for this project
# This file tells latexmk how to compile each document

# Chinese and Russian use system fonts through XeLaTeX.
if (grep { /cv_(cn|ru)(?:\.tex)?$/ } @ARGV) {
    $pdf_mode = 5;  # Use xelatex
    $pdflatex = 'xelatex %O %S';
} else {
    # Default to pdflatex for other files
    $pdf_mode = 1;  # Use pdflatex
}

# Output directory settings
$out_dir = 'build';
$aux_dir = 'build';
