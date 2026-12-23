# Preprint preparation

**Brad Hammerstron — Independent researcher.** Version 3.51 (22 December 2026).

[Download the compiled preprint (PDF)](../pdfs/Buhler-PT3.51-main.pdf). Both [Supplement A](../pdfs/Buhler-PT3.51-Supplement-A.pdf) and [Supplement B](../pdfs/Buhler-PT3.51-Supplement-B.pdf) are separate PDFs. All three builds and native numerical reproductions passed; see the [verification record](../pdfs/README.md).

[main.tex](main.tex) is the standalone scientific paper, with a title and abstract, keywords, numbered equations, methods, illustrative results and plots, discussion, conclusions, declarations and a complete bibliography. [Extended theory](../docs/theory.md), [derivations](../docs/derivations.md) and [validation protocols](../docs/validation.md) are supplementary technical material. The dependency-free [numerical checks](../reproduce.py) regenerate the main model's synthetic data and figures. The two [separate mathematical supplements](../supplements/README.md) each have standalone LaTeX source, numerical reproduction scripts, data, figures and conditional test protocols. They are not required for the main model.

## Build

From this directory, using a standard TeX Live or MiKTeX installation that includes amsmath, amssymb, geometry, booktabs, array, hyperref, PGFPlots, Latin Modern, microtype, xcolor, caption, titlesec, fancyhdr, and enumitem:

    pdflatex -interaction=nonstopmode -halt-on-error main.tex
    pdflatex -interaction=nonstopmode -halt-on-error main.tex

The embedded plot coordinates are derived from the checked numerical output; the manuscript does not depend on a network download or externally hosted figures. The bibliography is included in the TeX source, so BibTeX is not required. After compiling, visually inspect every page, check the log for undefined references, and verify the figures and captions against the CSV inputs. The published PDFs were compiled twice with TeX Live, and all pages were rendered and inspected. The exact build logs and tool versions are linked in the verification record.

## Supplement builds and reproduction

From the respective supplement directories, run `pdflatex -interaction=nonstopmode -halt-on-error partition.tex` or `pdflatex -interaction=nonstopmode -halt-on-error rank_two.tex` twice and inspect the logs and resulting PDFs. From the repository root:

    python reproduce.py
    python supplements/rotor/reproduce_rotor.py
    python supplements/quantum/reproduce_quantum.py

Core tests and optional illustrative calculations are reported separately. All three reorganized programs have been executed natively on GitHub Actions. The [verification wrapper](../scripts/verify_reproduction.py) compares their JSON output recursively against the committed reference results, with documented numerical tolerances. Run `python scripts/verify_reproduction.py` from the repository root to repeat the verification. Previous numerical values have been preserved, and the supplement data and source are traceable in version history. Retain the research draft's explicit status, cite the exact version or commit, and include all supplements as separate ancillary material when appropriate.

The [build workflow](../.github/workflows/pt351-pdf-build.yml) runs automatically on the dedicated `build/pt351-pdfs` branch or manually when dispatched. It commits the resulting files and previews only on that build branch; reviewed PDFs are published to `main` separately.

## Before formal submission

- Author review and independent scientific verification of every equation, disclosure and citation.
- Verify source and compiled PDF against the current [arXiv format requirements](https://info.arxiv.org/help/policies/format_requirements.html) and [submission overview](https://info.arxiv.org/help/submit/index.html). The source uses 11-point type and one-inch margins.
- Select the appropriate subject category and obtain endorsement if required.
- Choose the distribution license deliberately. **License remains undecided**; neither an open-source license nor a preprint-server distribution license has been granted here.
- Confirm contact details and any ORCID only if the author chooses to provide them.
- Archive the reviewed commit with the intended version citation. Do not assign a DOI or arXiv ID until an authorized service issues one.

The author reports no funding and no competing interests. AI-assisted development is disclosed in the paper. No formal submission has been made. Compilation and editorial review must not be mistaken for peer review or physical validation.
