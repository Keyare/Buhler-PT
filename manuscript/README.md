# Preprint preparation

**Brad Hammerstron — Independent researcher.** Model PT3.51 · manuscript build 3.51.2 · repository revision 3.52.0.

[Download the compiled preprint (PDF)](../pdfs/Buhler-PT3.51-main.pdf). [Supplement A](../pdfs/Buhler-PT3.51-Supplement-A.pdf) and [Supplement B](../pdfs/Buhler-PT3.51-Supplement-B.pdf) are separate PDFs. Use the [PDF and build record](../pdfs/README.md) to identify the exact source commit and test status for each published artifact. The previous [v3.51.1 prerelease](https://github.com/Keyare/Buhler-PT/releases/tag/v3.51.1) archives the independently checked historical computational/PDF artifacts. That prior verification does not establish current revision execution or compilation; consult the exact revision-specific build record.

[main.tex](main.tex) is the standalone scientific paper, with a title and abstract, keywords, numbered equations, methods, illustrative results and plots, discussion, conclusions, declarations and a bibliography. The [extended theory](../docs/theory.md), [derivations](../docs/derivations.md), [claim register](../docs/claim-register.md) and [validation protocols](../docs/validation.md) are supplementary technical material. The two original [mathematical supplements](../supplements/README.md) each provide standalone LaTeX source, numerical reproduction scripts, data, figures and conditional tests. They are not required for the main model and do not propose a physical carrier. The [geometry exploration](../docs/geometry-exploration.md), the [Stark calculation](../supplements/stark/README.md), and the [RF extension](../docs/rf-stack-control.md) are separately scoped investigations; do not incorporate them as empirical evidence for the independent core paper.

## Build

From this directory, using a standard TeX Live or MiKTeX installation that includes amsmath, amssymb, geometry, booktabs, array, hyperref, PGFPlots, Latin Modern, microtype, xcolor, caption, titlesec, fancyhdr, and enumitem:

    pdflatex -interaction=nonstopmode -halt-on-error main.tex
    pdflatex -interaction=nonstopmode -halt-on-error main.tex

The embedded plot coordinates are derived from the core numerical output. The manuscript does not depend on a network download or externally hosted figures. The bibliography is included in the TeX source, so BibTeX is not required. After compiling, visually inspect every page, check the log for undefined references and overfull boxes, and verify the figures and captions against the CSV inputs. Report the source commit, toolchain and exact artifact hashes in the build record; avoid attaching a new revision number to a PDF compiled from a different source revision.

## Supplement builds and reproduction

From the respective supplement directories, run `pdflatex -interaction=nonstopmode -halt-on-error partition.tex` or `pdflatex -interaction=nonstopmode -halt-on-error rank_two.tex` twice and inspect the logs and resulting PDFs.

From the repository root, verify the core and supplementary programs against the preserved numerical references, then run the structural model checks:

    python scripts/verify_reproduction.py
    python scripts/verify_model_structure.py

An optional verification report may be stored at a specified file path:

    python scripts/verify_reproduction.py --report PATH

The wrapper compares results against the immutable committed reference data; keep those original references intact. The direct core and supplementary generators can regenerate their own outputs, so run those in a disposable checkout if comparing with pristine reference files. See the [results index](../results/README.md) for precise reproduction commands, separate RF/geometry output directories, and expected results. A passing numerical comparison is evidence of agreement with the specified mathematical calculation, not physical validation or independent peer review.

The [build workflow](../.github/workflows/pt351-pdf-build.yml) and [artifact provenance](../pdfs/README.md) record which revision was checked and published. Use the actual recorded source commit, verification report and output hashes for any claim of successful execution or compilation.

## Review and release preparation

- Ask the author and independent scientific reviewers to inspect the assumptions, equations, disclosed limitations, derivations, numerical methods, references and predeclared rejection conditions in the [claim register](../docs/claim-register.md).
- Verify the exact source and compiled PDF against the current [arXiv format requirements](https://info.arxiv.org/help/policies/format_requirements.html) and [submission overview](https://info.arxiv.org/help/submit/index.html). The source uses 11-point type and one-inch margins.
- Select the appropriate subject category and obtain endorsement if required. No endorsement or submission has been claimed.
- Choose distribution licensing deliberately. **Licensing remains undecided**; neither an open-source license nor a preprint-server distribution license has been granted here.
- Confirm contact details and any ORCID only with the author's approval.
- Preserve a reviewed, immutable source commit, verification reports, compiled PDFs, checksums and citation metadata together. The prior v3.51.1 release provides this for that revision. Once revision 3.51.2's final reviewed artifacts are approved, publish its own pinned source commit and versioned prerelease rather than moving the existing tag. Do not describe a release as completed until it exists; do not assign a DOI or arXiv ID until issued by an authorized service.

See [how to contribute](../docs/start-here.md#how-to-contribute) to report mathematical errors, propose a candidate physical interaction, submit a falsification test or document new findings. Negative and inconclusive evidence is important. Review comments should identify the exact claim ID, source revision and assumptions tested.

The author reports no funding and no competing interests. AI-assisted development is disclosed in the paper. No formal submission has been made. Compilation and editorial review must not be mistaken for peer review or experimental validation.
