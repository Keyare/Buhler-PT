# Compiled preprint and mathematical supplements

**Brad Hammerstron · Independent researcher · Model PT3.51 · repository revision 3.51.1**

| Document | PDF | LaTeX source | Pages |
|---|---|---|---:|
| Main research preprint | [Buhler-PT3.51-main.pdf](Buhler-PT3.51-main.pdf) | [main.tex](../manuscript/main.tex) | 11 |
| Supplement A: illustrative orientational partition | [Buhler-PT3.51-Supplement-A.pdf](Buhler-PT3.51-Supplement-A.pdf) | [partition.tex](../supplements/rotor/partition.tex) | 2 |
| Supplement B: illustrative quantum rank-two operator | [Buhler-PT3.51-Supplement-B.pdf](Buhler-PT3.51-Supplement-B.pdf) | [rank_two.tex](../supplements/quantum/rank_two.tex) | 2 |

The main preprint is independent of the two optional mathematical examples. Neither supplement proposes a physical carrier.

## Build provenance and numerical verification

- [Successful full native GitHub Actions run](https://github.com/Keyare/Buhler-PT/actions/runs/51267260491), Ubuntu/Linux hosted runner.
- [Exact computational and PDF source commit](https://github.com/Keyare/Buhler-PT/commit/2bbc65381fa5064f9eddfa2b8e12fa0d4d15cef5); [generated artifacts commit](https://github.com/Keyare/Buhler-PT/commit/93f0af4c15c97ad27b7dad30db07ddb356d1a7b1). The release adds generated files and documentation of results without changing the compiled sources or numerical programs.
- [Native Python report](python-verification.json): Python 3.12.16, independent temporary directories, immutable committed reference JSON/CSV comparisons (relative tolerance 2 × 10⁻⁸; absolute tolerance 2 × 10⁻¹²).
- [Structural model verification](../results/model-structure-verification.json): independent tensor calculations, normalization and continuum convergence, stationary force integral and background dissipation checks.
- [Geometry study](../results/geometry-study.json): 2,376 coarse candidates; ten refined case checks passed; maximum relative refinement difference 0.0337%; maximum gate-off residual 5.26 × 10⁻⁷. A fresh isolated execution reproduced the newly generated native references. Mathematical reviewer also cross-checked the selected cases in a separate V8 implementation.
- [RF report](../results/rf-control.json): native Node.js execution including phase, finite-rate response, independent implicit midpoint solver and sensitivity; comparisons against prior V8 results passed. The relative-refinement diagnostic at numerical zeros is excluded from comparison because the ratio is round-off dominated; the raw near-zero force values are compared and independently tested.
- [LaTeX build report and SHA-256 checksums](latex-build-report.txt): TeX Live 2025, pdfTeX 1.40.28, two passes per document; no unresolved references or overfull/underfull boxes. All 15 pages were rendered to PNG and text extraction succeeded. This revision has not been exhaustively inspected page by page by a human.
- Markdown relative links, protected math syntax and SVG XML checks passed. Selected live GitHub math pages were also inspected before integration.
- [Reproduction workflow](../.github/workflows/pt351-pdf-build.yml) and [result index](../results/README.md).

| Native calculation | Maximum absolute JSON difference from immutable reference | Result |
|---|---:|---|
| Main model | 5.163 × 10⁻¹⁴ | PASS |
| Orientational partition | 8.403 × 10⁻¹⁹ | PASS |
| Quantum rank-two | 0 | PASS |

The successful numerical and compilation checks are not empirical validation, formal journal submission, or independent human peer review. See [build instructions](../manuscript/README.md), [validation manual](../docs/validation.md) and [citation metadata](../CITATION.cff). Licensing remains undecided.
