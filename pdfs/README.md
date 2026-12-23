# Compiled preprint and mathematical supplements

**Brad Hammerstron · Independent researcher · Version 3.51 · 22 December 2026**

| Document | PDF | LaTeX source | Pages |
|---|---|---|---:|
| Main research preprint | [Buhler-PT3.51-main.pdf](Buhler-PT3.51-main.pdf) | [main.tex](../manuscript/main.tex) | 10 |
| Supplement A: illustrative orientational partition | [Buhler-PT3.51-Supplement-A.pdf](Buhler-PT3.51-Supplement-A.pdf) | [partition.tex](../supplements/rotor/partition.tex) | 2 |
| Supplement B: illustrative quantum rank-two operator | [Buhler-PT3.51-Supplement-B.pdf](Buhler-PT3.51-Supplement-B.pdf) | [rank_two.tex](../supplements/quantum/rank_two.tex) | 2 |

The main preprint is independent of the two optional mathematical examples. Neither supplement proposes a physical carrier.

## Build provenance

- [Successful GitHub Actions run](https://github.com/Keyare/Buhler-PT/actions/runs/51244167088) on the standard Ubuntu/Linux hosted runner.
- [Exact source commit](https://github.com/Keyare/Buhler-PT/commit/013d1a4995764628f0a137521161b84486b9aacc) for the published PDF build.
- [Native Python verification report](python-verification.json): Python 3.14.4; all three programs executed successfully; all reported values compared recursively against the committed reference JSON, with relative tolerance 2 × 10⁻⁸ and absolute tolerance 2 × 10⁻¹².
- [LaTeX build report and SHA-256 checksums](latex-build-report.txt): TeX Live 2025, pdfTeX 1.40.28; two passes per document; no unresolved references or overfull/underfull boxes in the final compilation.
- All 14 rendered pages were visually inspected; the final changed pages were checked again after pagination, chart legend and table adjustments.
- The [workflow](../.github/workflows/pt351-pdf-build.yml) and [verification wrapper](../scripts/verify_reproduction.py) are included. All original mathematical numerical reference files remain unchanged.

| Native calculation | Maximum absolute difference from stored numeric values | Result |
|---|---:|---|
| Main effective model | 5.162537064506978 × 10⁻¹⁴ | PASS |
| Orientational partition supplement | 8.402566836762613 × 10⁻¹⁹ | PASS |
| Quantum rank-two supplement | 0 | PASS |

The tolerance test is a reproducibility check of the numerical implementation and specified assumptions; it is not empirical validation or independent scientific peer review. See [build instructions](../manuscript/README.md), [validation manual](../docs/validation.md), and [citation metadata](../CITATION.cff). Licensing remains undecided.
