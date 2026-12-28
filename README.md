# cv

Source for my LaTeX CV. The latest HTML version built from this repository is available:
- English version: [cv.zhaochi.ru](https://cv.zhaochi.ru)
- Chinese version: [cv.zhaochi.ru/cn](https://cv.zhaochi.ru/cn)

## Building the CV

Run `make` to build all three languages in **A (Classic)**. The root PDFs
are used for publication. English uses pdfLaTeX, and Chinese and Russian
use XeLaTeX with STSong, Heiti SC and Times New Roman.

| Command | Output |
| --- | --- |
| `make` | `cv.pdf`, `cv_cn.pdf` and `cv_ru.pdf` |
| `make cv`, `make cn` or `make ru` | One language |
| `make PALETTE=B` | Three previews in `build/colors/B/` |
| `make cv PALETTE=F` | English preview in `build/colors/F/cv.pdf` |
| `make palettes` | All 18 PDFs under `build/colors/A/` through `build/colors/F/` and A in the root |

[cv-palettes.tex](cv-palettes.tex) defines A (Classic), B (Navy), C (Pine),
D (Burgundy), E (Iris) and F (Charcoal and bronze). Direct compilation
also defaults to A. Choosing B through F with Make leaves the root PDFs unchanged.

## Pre-commit Hooks

This repository uses the [pre-commit](https://pre-commit.com/) package manager to run hooks before each commit.

First install pre-commit:

```bash
brew install pre-commit
```

Then install the git hooks:

```bash
pre-commit install
```

The hook configuration is stored in [`.pre-commit-config.yaml`](.pre-commit-config.yaml). The specific hook being run is `latexindent`, and its behaviour can be configured in [`.latexindent.yaml`](.latexindent.yaml).

## VS Code Extension

It is also convenient to use the [LaTeX Workshop](https://marketplace.visualstudio.com/items?itemName=James-Yu.latex-workshop) extension for VS Code to build and preview the LaTeX files. Configure the `latexindent` command line arguments in the extension settings to match the configuration in [`.pre-commit-config.yaml`](.pre-commit-config.yaml).

## CI/CD

This repository uses GitHub Actions to deploy the HTML version to GitHub Pages. The workflow configuration is stored in [`.github/workflows/deploy-to-pages.yml`](.github/workflows/deploy-to-pages.yml). It uses [pdf2htmlEX](https://github.com/pdf2htmlEX/pdf2htmlEX) to convert the PDF to HTML.

## License

This repository is licensed under the MIT License. See [LICENSE](LICENSE) for more information.

**Note:** None of the information in this CV is particularly sensitive and it is in fact meant to be public. However, if you are considering forwarding my CV to a potential employer, please reach out to me first on LinkedIn or by email.
