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

## The missing field or force: active research objective

**We are still looking for the hidden field or force that will complete this theory.** PT3.51 describes how an electrically prepared material might control momentum exchange with an independently driven environment, but does not yet identify the physical carrier of that interaction. Here “hidden” means unidentified; it does not imply that a new fundamental field exists. **The search is intentionally unrestricted by classical physics.** Classical, quantum, relativistic, nonclassical, emergent, and presently unknown field or force theories are eligible. A candidate is not excluded because its microscopic dynamics are incompatible with a classical model or are not yet understood. No particular carrier, classical equation of motion, or microscopic interaction is required.

The following are target **effective behaviors of PT3.51**, not requirements that a candidate obey classical laws at the fundamental level. Equivalent mechanisms may reproduce these behaviors by entirely different physics:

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
- **Self-consistent dynamics.** Supply a mathematically defined interaction, its regime of validity, and accountable energy and momentum exchange; the underlying law need not be classical.
- **Independent testability.** Derive the effective response or identify precisely where it differs, give quantitative predictions and comparison tests, and explain any departures from experimentally established results. The existing microscopic examples are optional and are not selection filters.

See [the full field-selection criteria](docs/theory.md#10a-the-missing-field-or-force-active-research-objective) for physical qualifications and the [validation manual](docs/validation.md) for tests. These criteria describe the behavior to explain, not restrictions on what physical mechanism may explain it. Ordinary forces remain experimental controls, not eligibility constraints. Candidates that require a revised effective law are retained as distinct research variants; none is accepted as established without evidence.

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
