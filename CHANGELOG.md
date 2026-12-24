# Changelog

## 3.52.0 — 24 December 2026

- Added the [Stark quenching calculation](supplements/stark/README.md) for proposed dark particle 1151906 and the inputs for ten other candidates. The [candidate list](supplements/stark/README.md#candidate-analogs) includes the ordinary analogs for each property.
- Compared its proposed broadband emission with [43 COBE/FIRAS channels](supplements/stark/spectrum.md). The fit gives no significant signal. The abundance of all eleven remains unknown.
- Removed device layouts and apparatus comparisons. Retained the PT3.51 preprint, both original PDF supplements, the mathematical studies and their numerical references.

## 3.51.2 — second review revision (preprint draft)

The model remains PT3.51. This revision documents mathematical qualifications and improves research traceability. No experimental validation, newly identified carrier or external scientific peer-review acceptance is claimed.

- Clarified the stationary thermal branch's fixed-parameter rate-denominator and dissipation bound: nonnegative local dissipation is bounded by the no-response reference; excess integrated over the same finite active region is nonpositive. This is not a claim of energy generation and does not cover dynamic RF.
- Qualified the quasistatic RF phase-null statement: the joint local waveform distribution must be exchange-symmetric. Time-asymmetric waveforms can require a separate, nonzero quasistatic mean calculation even with matched means.
- Distinguished fixed-material weighting, numerical resolution, physical span and electrical tag-budget comparison in the geometry interpretation. Conditional normalized ratios do not establish absolute measured thrust or physical optimization.
- Expanded the scientific claim register and validation workflow and clarified the reader-facing evidence levels and glossary.
- Revised the results index and manuscript-preparation instructions to prioritize immutable-reference verification and identify the exact checked revision. Added separately scoped RF waveform outputs and retained previous reproducibility references. Extended geometry search: 8,874 rows and 50 independent-mesh/refinement checks; harmonic RF screen: 1,440 rows with ten mathematical/numerical checks and independent time integration of selected high-response samples. Updated layout and waveform graphics, and expanded the measurement schema.

The [previous public prerelease v3.51.1](https://github.com/Keyare/Buhler-PT/releases/tag/v3.51.1) remains a stable citation target for that revision, including its compiled artifacts. Revision 3.51.2-specific native execution and PDF compilation status must be established from the actual [build records](pdfs/README.md), not inherited from the previous release. Licensing is undecided.

## 3.51.1 — 22 December 2026 (repository review revision)

The model name remains PT3.51. This repository revision improves the presentation, separation of evidence, numerical methods and research documentation; it is not a claim of an experimentally validated new physical model.

- Added reader paths, a plain-language introduction and glossary, more explicit chart captions, a validation roadmap and a contribution pathway.
- Clarified exploratory geometry and normalized force comparisons, their assumed parameters, distinction between mathematical sites and physical plates, and the need for independent scale and range calibration. Withdrawn unsupported numerical extrapolation to physical thrust in newtons. Geometry and RF extensions remain separate from the independent preprint.
- Added calibrated response-site weights, continuum-limit and normalization/parameter-identifiability conventions, and finite driven-region/background-dissipation accounting.
- Added structured claim, evidence and rejection criteria; strengthened validation precursor tests, preregistration, held-out predictions, uncertainty reporting, charge-order/parity comparisons and RF artifact controls.
- Indexed the separate geometry and RF reproduction methods and outputs, with immutable comparison of historical core numerical references rather than silently replacing them.
- Revised repository citation metadata and submission/review guidance. Licensing remains undecided. This is an unpublished research proposal; no independent scientific peer review, formal preprint submission, experimental validation or physical carrier identification is claimed.

Prior native Python/PDF verification applies to the earlier identified source commit and artifacts. Verification and rendering of this revised source are tracked separately by the revision's CI and PDF build records; the changelog is not a verification certificate.

## 3.51 — 22 December 2026 (scientific preprint preparation)

- Added clear attribution to Charles Buhler's publicly presented mathematical starting point, with direct timestamped primary-source links.
- Separated those proposed equations from the independent tensor/statistical-force development and from any empirical claim.
- Prepared an arXiv-style, authored LaTeX manuscript; added citation metadata, declarations, reproducibility and pre-submission instructions.
- Preserved the mathematical model, synthetic result tables, code, original references and validation protocols. Added the two public recordings solely for intellectual provenance.

- Added an explicit open research objective for the unidentified field or force and thirteen screening requirements, distinguishing mandatory effective responses from optional microscopic realizations. No mathematical assumptions, numerical results or references were changed.

- Clarified the distinction between the effective model and the subsequent physical identification and test of its carrier. Existing equations, simulations and bibliography are unchanged.

- Streamlined the open research objective to describe the unknown interaction and its target properties without prescribing a physical framework to readers.

- Moved the illustrative orientational partition derivation, exact numerical checks, plot, data and assumption-specific test protocol to `supplements/rotor/`. The effective model, cubic force law, independent gap calibration, quantum derivation, and core numerical results are retained. The supplementary calculation is not a proposed physical carrier.

- Relocated the rank-two spin-operator illustration and its conditional identities, data, figure, reproduction program, reference and assumption-specific test protocol to `supplements/quantum/`. The main manuscript now states the effective theory without either optional microscopic construction. Main validation tests are renumbered T1–T8; all core equations, assumptions and numerical values are unchanged. All original literature references remain available across the main work and supplements.

- Executed all three native Python reproduction programs on GitHub Actions and compared every reported value with the preserved references. Compiled and visually inspected three separate polished PDFs, with build provenance, checksums and logs in `pdfs/`. Corrected a LaTeX alignment issue without changing the mathematics; original numerical references are retained. Independent scientific review and physical validation remain outstanding.

Earlier 3.51 repository revisions introduced the complete technical hypothesis, the exact rotor and quantum checks, the experimental validation manual, and the independent bibliography.
