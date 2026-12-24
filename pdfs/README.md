# Compiled preprint and mathematical supplements

**Brad Hammerstron · Independent researcher · Model PT3.51 · PDF build 3.51.2**

Repository revision 3.52.0 retains these files unchanged. The new [Stark study](../supplements/stark/README.md) is available separately.

| Document | PDF | LaTeX source | Pages |
|---|---|---|---:|
| Independent main research preprint | [Buhler-PT3.51-main.pdf](Buhler-PT3.51-main.pdf) | [main.tex](../manuscript/main.tex) | 12 |
| Supplement A: illustrative orientational partition | [Buhler-PT3.51-Supplement-A.pdf](Buhler-PT3.51-Supplement-A.pdf) | [partition.tex](../supplements/rotor/partition.tex) | 2 |
| Supplement B: illustrative quantum rank-two operator | [Buhler-PT3.51-Supplement-B.pdf](Buhler-PT3.51-Supplement-B.pdf) | [rank_two.tex](../supplements/quantum/rank_two.tex) | 2 |

The main preprint does not require the two separate illustrative mathematical supplements. Neither identifies a physical carrier.

## Provenance

- Original and extended computations executed natively on [GitHub Actions run 51272295914](https://github.com/Keyare/Buhler-PT/actions/runs/51272295914), exact [computational source b188dced](https://github.com/Keyare/Buhler-PT/commit/b188dceddcfe2b77f95f0b137d727bb291777cb8). All numerical programs and reference checks passed, including the independent RF temporal audit. The combined job subsequently flagged a bare-star subscript in the new Markdown RF derivation; the correction affected documentation only. Reports were recovered from the native job's JSON output and preserved; the numerical programs and the compiled manuscript source were unchanged.
- Separate native [extended geometry preflight](https://github.com/Keyare/Buhler-PT/actions/runs/51271645672) and [asymmetric waveform preflight](https://github.com/Keyare/Buhler-PT/actions/runs/51271382005) generated the new immutable reference tables. The full numerical run regenerated and compared both before publication.
- Final [documentation and PDF compilation proof run 51273057754](https://github.com/Keyare/Buhler-PT/actions/runs/51273057754) passed on [exact PDF source 43a29124aab80c1f7ef86b87116f987c9f9946f8](https://github.com/Keyare/Buhler-PT/commit/43a29124aab80c1f7ef86b87116f987c9f9946f8); [generated artifact commit 2e00aef98fe31249a57d86552db1c684b8c1a2e4](https://github.com/Keyare/Buhler-PT/commit/2e00aef98fe31249a57d86552db1c684b8c1a2e4). This source differs from the published tree only in the temporary build workflow, generated artifacts and build-record documentation. The corrected public Markdown and SVG structure passed.
- [LaTeX build report and SHA-256 checksums](latex-build-report.txt): TeX Live 2025, pdfTeX 1.40.28, two passes for each document; no unresolved references or overfull/underfull box warnings. Text extraction succeeded for all PDFs and all 16 pages were rendered with Poppler. The AI editor visually checked all rendered page proof sheets (layout, headings, equations, charts, tables, footer and bibliography); no unintended overlap or clipping noted. This is a layout audit at proof-sheet scale, not independent human peer review. [Immutable proof sheets and individual rendered pages](https://github.com/Keyare/Buhler-PT/tree/2e00aef98fe31249a57d86552db1c684b8c1a2e4/pdf-preview).
- [Production workflow](../.github/workflows/pt351-pdf-build.yml) rechecks the complete numerical package and builds PDFs on the public revision. [Previous v3.51.1 prerelease](https://github.com/Keyare/Buhler-PT/releases/tag/v3.51.1) remains unchanged as a numerical/source archive; its release-page relative links are corrected independently.

## Native numerical verification

| Program or verification | Result |
|---|---|
| [Core and two mathematical supplements](python-verification.json) | PASS on Python 3.12.16; immutable JSON and CSV comparison |
| [Independent structural checks](../results/model-structure-verification.json) | PASS: traces, continuity, normalization, 180 stationary dissipation cases, 1,080 nonstationary entropy cases, analytic target lag, time-asymmetric three-state counterexample |
| [Original geometry](../results/geometry-study.json) | PASS; 2,376 samples verified against historical references |
| [Extended geometry](../results/geometry-extended.json) | PASS; 8,874 samples, 50 selected fine-grid and independent mesh checks, maximum direct-mesh residual 5.43 × 10⁻¹⁶ |
| [Original RF](../results/rf-control.json) | PASS natively in Node 22; reference comparisons and prior independent integration |
| [New harmonic waveform study](../results/rf-asymmetric.json) | PASS; 1,440 rows, ten declared checks, immutable native preflight references regenerated |
| [Independent harmonic-waveform audit](../results/rf-waveform-structure.json) | PASS; maximum relative selected-case implicit midpoint versus exponential solution difference 4.89 × 10⁻⁶ (0.000489%); higher-frequency diagnostic and limiting rate-weighted response |

The numerical and compilation checks certify conditional mathematical calculations, not empirical thrust, independent laboratory validation, a physically identified carrier or acceptance by a scientific journal. [Build instructions](../manuscript/README.md) · [Data and figures](../results/README.md) · [Validation manual](../docs/validation.md) · [Citation metadata](../CITATION.cff). Licensing remains undecided.
