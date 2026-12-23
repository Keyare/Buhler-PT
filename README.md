# Buhler-PT3.51-bound-charge-model

**A conditional theory of spatial charge order and driven-medium momentum exchange**

**Brad Hammerstron** · Independent researcher

Version 3.51 · 22 December 2026 · Physics preprint draft; not submitted, peer reviewed, or experimentally established.

**The starting point of this theory was Charles Buhler’s equations**, as publicly presented in his [29 August 2026 conference presentation (12:35)](https://www.youtube.com/watch?v=H3uQ9DObmZU&t=755s), with earlier mathematical motivation in his [2 August 2025 interview (23:22)](https://www.youtube.com/watch?v=VuOx7n77G78&t=1402s). PT3.51 is an independent theoretical development; it does not claim to reproduce, verify, or receive endorsement of Buhler’s physical proposal.

## Abstract

PT3.51 asks whether an electrically prepared solid can control a directional statistical force by coupling to an independently maintained, nonequilibrium environment. The model represents the material response by a symmetric, traceless three-dimensional tensor and uses two independent scalar invariants to determine a two-state transition process. A signed force follows from a closed spatial integral of the state population against the state free-energy difference. The proposal differs from a scalar electric-pressure law: the order, depth, and orientation of the material's internal electrical state can matter even when the terminal electrical readings and total stored energy agree.

The central advance is a conditional microscopic derivation of the cubic invariant from oppositely coupled orientable centers, including the next-order correction. An alternative quantum rank-two construction supplies spin-dependent selection rules and a strict cancellation for a pure spin-3/2 interaction. The theory also gives tests for charge retention, polarity, layer axes, interaction length, charge redistribution, and driven-state kinetics.

The mathematical results are reproducible consequences of specified assumptions, not evidence of an unidentified field. The physical carrier, material coupling, drive, momentum receiver, and absolute force remain unestablished. No measured anomalous force or historical experimental dataset is used or fitted.

![Concept diagram: separated electrical preparation, interaction model, and external reaction](figures/concept.svg)

## Read and reproduce

| Material | Contents |
|---|---|
| [Preprint manuscript (LaTeX source)](manuscript/main.tex) | Standalone arXiv-style paper with author, numbered equations, results, figures, declarations, and bibliography |
| [Preparing the preprint](manuscript/README.md) | Build commands, submission checklist, authorship and license status |
| [Theory paper](docs/theory.md) | Definitions, physical assumptions, full equations, limiting cases, predictions, and scope |
| [Mathematical derivations](docs/derivations.md) | Step-by-step electrostatics, statistical kinetics, geometric force, microscopic and quantum derivations |
| [Validation manual](docs/validation.md) | Ordered experiments, controls, independent parameter estimation, uncertainty, data schema, and rejection conditions |
| [References](docs/references.md) | Independent scientific literature plus the publicly available starting-point recordings |
| [Reproduction program](reproduce.py) | Dependency-free Python numerical checks; regenerates data and graphics |
| [Verification output](results/verification.json) | Locally executed conditional checks and numerical results |
| [Results and figure files](results/README.md) | Reproduction commands, CSV data, and figure index |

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
| Closed-loop force and symmetry conditions | Derived within the assumed open-system model |
| Electrostatic endpoint and charge-profile constraints | Derived for ideal planar geometry |
| Classical cubic and fifth-order free-energy response | Derived for the hypothetical orientable centers |
| Quantum rank-two selection rule | Derived for the specified isolated spin Hamiltonian |
| Actual coupling between trapped charge and the proposed tensor | Hypothesis; measure independently |
| Actual nonequilibrium population and its rates | Hypothesis; identify and measure |
| Net measurable body force and its absolute magnitude | Unvalidated; must close momentum and energy balance |

**How to challenge the model:** reproduce the mathematics first. Then independently identify a candidate carrier and its response operator, calibrate the electrical profiles and transition rates without force fitting, and test frozen sign, null, magnitude, and reaction predictions using the validation manual.

This repository does not claim reactionless propulsion, unlimited energy, or verified performance in any apparatus. An internal force on a component is not a net force on the complete assembly. Public release of this research proposal does not presume endorsement by any researcher.

## Citation, disclosures, and access

Use [CITATION.cff](CITATION.cff) for citation metadata. The complete mathematical model, deterministic simulation code, numerical results, and validation protocols are provided in this repository. No human or animal participant data, external funding, or competing interests are declared. ChatGPT assisted with literature retrieval, derivation, numerical implementation and manuscript preparation. The author should review the complete draft before formal submission. Licensing remains undecided; public access does not imply a license grant. No DOI or arXiv identifier has been issued.
