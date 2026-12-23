# Preprint preparation

**Brad Hammerstron — Independent researcher.** Version 3.51 (22 December 2026).

[main.tex](main.tex) is the standalone scientific paper, with a title and abstract, keywords, numbered equations, methods, illustrative results and plots, discussion, conclusions, declarations and a complete bibliography. [Extended theory](../docs/theory.md), [derivations](../docs/derivations.md) and [validation protocols](../docs/validation.md) are supplementary technical material. The dependency-free [numerical checks](../reproduce.py) regenerate the main model's synthetic data and figures. The [separate mathematical supplement](../supplements/rotor/README.md) has its own standalone LaTeX source and reproduction program.

## Build

From this directory, using a standard TeX Live or MiKTeX installation that includes amsmath, amssymb, geometry, booktabs, hyperref, and PGFPlots:

    pdflatex -interaction=nonstopmode -halt-on-error main.tex
    pdflatex -interaction=nonstopmode -halt-on-error main.tex

The embedded plot coordinates are derived from the checked numerical output; the manuscript does not depend on a network download or externally hosted figures. The bibliography is included in the TeX source, so BibTeX is not required. After compiling, visually inspect every page, check the log for undefined references, and verify the figures and captions against the CSV inputs. The source has been prepared to arXiv-style formatting, but compiled-PDF verification remains necessary if no TeX build is available.

## Before formal submission

- Author review, independent verification and confirmation of every equation, disclosure and citation.
- Verify source and compiled PDF against the current [arXiv format requirements](https://info.arxiv.org/help/policies/format_requirements.html) and [submission overview](https://info.arxiv.org/help/submit/index.html). The source uses 11-point type and one-inch margins.
- Select the appropriate subject category and obtain endorsement if required.
- Choose the distribution license deliberately. **License remains undecided**; neither an open-source license nor a preprint-server distribution license has been granted here.
- Confirm contact details and any ORCID only if the author chooses to provide them.
- Archive the reviewed commit with the intended version citation. Do not assign a DOI or arXiv ID until an authorized service issues one.

The author reports no funding and no competing interests. AI-assisted development is disclosed in the paper. No formal submission has been made. Compilation and editorial review must not be mistaken for peer review or physical validation.
