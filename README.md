# Buhler-PT3.51-bound-charge-model

**A conditional theory of spatial charge order and driven-medium momentum exchange**

**Brad Hammerstron** · Independent researcher

Version 3.51 · 22 December 2026 · Physics preprint draft; not submitted, peer reviewed, or experimentally established.

**The starting point of this theory was Charles Buhler’s equations**, as publicly presented in his [29 August 2026 conference presentation (12:35)](https://www.youtube.com/watch?v=H3uQ9DObmZU&t=755s), with earlier mathematical motivation in his [2 August 2025 interview (23:22)](https://www.youtube.com/watch?v=VuOx7n77G78&t=1402s). PT3.51 is an independent theoretical development; it does not claim to reproduce, verify, or receive endorsement of Buhler’s physical proposal.

## Download the research papers

- **[Main preprint (PDF)](pdfs/Buhler-PT3.51-main.pdf)** — the independent PT3.51 effective theory.
- [Mathematical Supplement A (PDF)](pdfs/Buhler-PT3.51-Supplement-A.pdf) — illustrative orientational partition derivation.
- [Mathematical Supplement B (PDF)](pdfs/Buhler-PT3.51-Supplement-B.pdf) — illustrative quantum rank-two operator derivation.

All three native Python reproduction programs and LaTeX builds passed. See the [build and verification record](pdfs/README.md). The supplements remain separate from the main theory.

## Abstract

PT3.51 asks whether an electrically prepared solid can control a directional statistical force by coupling to an independently maintained, nonequilibrium environment. The model represents the material response by a symmetric, traceless three-dimensional tensor and uses two independent scalar invariants to determine a two-state transition process. A signed force follows from a closed spatial integral of the state population against the state free-energy difference. The proposal differs from a scalar electric-pressure law: the order, depth, and orientation of the material's internal electrical state can matter even when the terminal electrical readings and total stored energy agree.

The central construction is the tensor-dependent effective spatial-loop force and its charge-order predictions. The theory also gives tests for charge retention, polarity, layer axes, interaction length, charge redistribution, and driven-state kinetics.

The mathematical results are reproducible consequences of specified assumptions, not evidence of an unidentified field. The physical carrier, material coupling, drive, momentum receiver, and absolute force remain unestablished. No measured anomalous force or historical experimental dataset is used or fitted.

![Concept diagram: separated electrical preparation, interaction model, and external reaction](figures/concept.svg)

## The missing field or force: active research objective

**We are still looking for the hidden field or force that will complete this theory.** PT3.51 describes how an electrically prepared material might control momentum exchange with an independently driven environment, but does not yet identify the physical carrier of that interaction.

The following are the effective properties of the proposed interaction that a physical completion of PT3.51 would need to explain:

- **External momentum exchange.** Carry directed momentum and provide an identifiable opposite reaction.
- **Coupling to retained electrical states.** Respond to spatially distributed bound and/or trapped charge and the separately calibrated material response, not just terminal voltage or total charge.
- **Effective tensor response and two independent invariants.** Reproduce the effective rank-two coupling and distinguish its quadratic and cubic invariants; the underlying carrier need not itself be a tensor field.
- **Internal states and complementary transition pathways.** Provide two distinguishable effective sectors and two forward/reverse transition channels, or equivalent derived dynamics.
- **Independent energy-gap and kinetic responses.** Allow the energy contrast and transition activity to respond independently, rather than to a single retracing scalar coordinate.
- **Nonequilibrium activity and energy supply.** Support a maintained drive, measurable dissipation, and zero stationary loop force in the equilibrium or gate-off limit.
- **Spatial overlap and distinguishable internal charge order.** Have a measurable spatial kernel and range that preserve the asymmetry and overlap driving the signed response.
- **Directionality and symmetry.** Reproduce signed force, mirror reversal, charge-order sensitivity, and the predicted nulls and orientation symmetries within the model's assumptions.
- **Charge-history and frequency response.** Respond consistently to retained-charge redistribution and measured relaxation; derive any finite-speed or frequency-dependent response.
- **Physical accessibility and environmental dependence.** Be present or excitable under the claimed conditions, with predicted shielding, pressure, temperature and boundary dependence; vacuum operation, if proposed, needs a vacuum-compatible carrier.
- **Adequate independently calibrated force scale.** Predict absolute force in newtons from independently measured coupling, carrier energy/density and geometry, with adequate energy and momentum capacity.
- **Self-consistent dynamics.** Supply a mathematically defined interaction, its regime of validity, and accountable energy and momentum exchange.
- **Independent testability.** Derive the effective response or identify precisely where it differs, provide quantitative predictions and comparison tests, and make the proposed interaction experimentally falsifiable.

See [the full field-selection criteria](docs/theory.md#10a-the-missing-field-or-force-active-research-objective) for physical qualifications and the [validation manual](docs/validation.md) for tests. These are properties of the conditional model, not measurements of an identified field.

## Read and reproduce

| Material | Contents |
|---|---|
| [Preprint manuscript (LaTeX source)](manuscript/main.tex) | Standalone arXiv-style paper with author, numbered equations, results, figures, declarations, and bibliography |
| [Preparing the preprint](manuscript/README.md) | Build commands, submission checklist, authorship and license status |
| [Theory paper](docs/theory.md) | Definitions, physical assumptions, full equations, limiting cases, predictions, and scope |
| [Mathematical derivations](docs/derivations.md) | Step-by-step electrostatics, statistical kinetics and the geometric force law |
| [Mathematical supplements](supplements/README.md) | Separate, optional mathematical constructions, derivations, numerical results and their conditional tests |
| [Validation manual](docs/validation.md) | Ordered experiments, controls, independent parameter estimation, uncertainty, data schema, and rejection conditions |
| [References](docs/references.md) | Independent scientific literature plus the publicly available starting-point recordings |
| [Reproduction program](reproduce.py) | Dependency-free Python numerical checks; regenerates data and graphics |
| [Verification output](results/verification.json) | Preserved reference results for the conditional tests |
| [Native Python verification](pdfs/python-verification.json) | Executed all three programs and compared all values against their committed references |
| [Results and figure files](results/README.md) | Reproduction commands, CSV data, and figure index |

The mathematical supplements illustrate how a cubic invariant can arise under additional assumptions. They are not necessary assumptions of PT3.51 and do not identify the physical interaction.

## Two defining predictions

### 1. Order can matter even when external electrical readings agree

The idealized A and B profiles below have the same total trapped charge, centroid, boundary fields and stored electric-field energy. Their internal fields are reversed in spatial order and sign. The model predicts opposite signed responses at zero applied bias, provided the external drive remains active. A symmetric profile C is predicted to give zero at that bias.

![Three matched internal field profiles](figures/profiles.svg)

![Calculated signed force as normalized bias changes](figures/bias.svg)

### 2. Material orientation can alter direction

With two differently prepared anisotropic layers, changing only the relative material-axis angle changes the tensor invariants and can reverse the sign. The example is not a universal angle rule and is not measured data.

![Calculated relative-angle dependence](figures/orientation.svg)

## Validation status

| Claim | Status |
|---|---|
| Native Python verification and PDF compilation | Passed; all three papers built and inspected ([record](pdfs/README.md)) |
| Closed-loop force and symmetry conditions | Derived within the assumed open-system model |
| Electrostatic endpoint and charge-profile constraints | Derived for ideal planar geometry |
| Actual coupling between trapped charge and the proposed tensor | Hypothesis; measure independently |
| Actual nonequilibrium population and its rates | Hypothesis; identify and measure |
| Net measurable body force and its absolute magnitude | Unvalidated; must close momentum and energy balance |

**How to challenge the model:** reproduce the mathematics first. Then independently identify a candidate carrier and its response operator, calibrate the electrical profiles and transition rates without force fitting, and test frozen sign, null, magnitude, and reaction predictions using the validation manual.

This repository does not claim reactionless propulsion, unlimited energy, or verified performance in any apparatus. An internal force on a component is not a net force on the complete assembly. Public release of this research proposal does not presume endorsement by any researcher.

## Citation, disclosures, and access

Use [CITATION.cff](CITATION.cff) for citation metadata. The complete mathematical model, deterministic simulation code, numerical results, and validation protocols are provided in this repository. No human or animal participant data, external funding, or competing interests are declared. ChatGPT assisted with literature retrieval, derivation, numerical implementation and manuscript preparation. The author should review the complete draft before formal submission. Licensing remains undecided; public access does not imply a license grant. No DOI or arXiv identifier has been issued.
