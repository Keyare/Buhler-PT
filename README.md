# Paddle · Device lab

**[Open Paddle](https://keyare.github.io/Buhler-PT/?v=3.1)** · [Equations and downloads](https://keyare.github.io/Buhler-PT/?v=3.1#equations) · [Guide](device-lab/README.md) · [Standalone HTML](device-lab/index.html)

Paddle opens on a nine-blade assembly. Switch between **T-blade**, **Flat plates**, **Cone** and **Curve**, change the layer count and spacing, and rotate the 3D view. **Optimize gaps** searches for a better layout while keeping the rest of the design fixed. Each equation in the catalog has a plain-language explanation, a LaTeX download and a runnable Python example.

**Designer → Particles** changes the modeled thrust using each featured particle’s conversion and decay parameters. **Designer → Charge** sets electrode polarity, relative permittivity and layer voltages. Add a second layer to try a charge ratio such as 2∶1. **Stacking** compares a shared stream with a fresh supply at each gap. The separate charge-overlap score has no established conversion to extra thrust.

**Plate study**, **Reverse**, **Sweep** and **Readings** start with the current design. **Compare** opens separate tests of the three featured candidates. The [original 1–48 layer study](device-lab/study/README.md) is also available.

Paddle explores the DM-CONVERGE hypothesis. Its calculations are conditional on the assumed populations and interaction. Physical thrust and a sustainable source remain unverified.

---

# Buhler-PT 3.52.0

**A conditional theory of spatial charge order and driven-medium momentum exchange**

PT3.51 bound-charge model · [Repository revision 3.52.0](CHANGELOG.md) · Unsubmitted preprint draft. Peer review and experimental confirmation remain open.

**The starting point of this theory was Charles Buhler’s equations**, as publicly presented in his [29 August 2026 conference presentation (12:35)](https://www.youtube.com/watch?v=H3uQ9DObmZU&t=755s), with earlier mathematical motivation in his [2 August 2025 interview (23:22)](https://www.youtube.com/watch?v=VuOx7n77G78&t=1402s). PT3.51 is an independent theoretical development; it does not claim to reproduce, verify, or receive endorsement of Buhler’s physical proposal.

## Start here — what is this idea?

PT3.51 asks whether the **arrangement of electrical charge inside a material** could control the direction or strength of a force produced by interaction with a still-unidentified physical field or environment. Two electrically prepared bodies can have similar external electrical readings yet very different internal charge distributions. If the proposed coupling exists, reversing that internal order could reverse the modeled force.

The proposal is a mathematical model for the *response*, not a discovery of the interaction that produces it. The equations demonstrate conditional relationships; a real material coupling, the external interaction, its dynamics and absolute force still need to be identified experimentally. The model does not establish that a device can propel itself.

## Stark quenching and a proposed dark particle

An electric field can shorten the life of an excited state through **Stark quenching**. If particles arrive equally from opposite directions, reversing the order of strong and weak fields could change where they decay and reverse the momentum transferred to the material.

We have identified **11 hypothetical dark-particle configurations**. [Candidate 1151906](supplements/stark/README.md) and the [**ten other candidates**](supplements/stark/README.md#candidate-analogs) share two ordinary analogs. The **hydroxyl radical (OH)** illustrates the paired energy levels. **Metastable hydrogen (2S)** illustrates Stark quenching. Only 1054689 and 1055689 also have a mass close to **dipositronium (Ps₂)**. These comparisons describe individual properties and leave the particles’ identities open.

We have found no evidence that these particles are abundant in space. The [COBE/FIRAS comparison](supplements/stark/spectrum.md) tested only 1151906 and found no significant microwave signal under the assumed emission model.

![Concept diagram: electrical preparation informs a proposed material response; an unidentified interaction mediates force and energy/momentum exchange](figures/concept.svg)

**Reading the diagram:** The electrical state is prepared in the material on the left. The middle represents how the proposed interaction would respond; the right distinguishes the resulting signed body force from the external reaction that must be investigated. The diagram is a hypothesis map, not an apparatus or a measured interaction.

| What would you like to do? | Start here |
|---|---|
| Understand the idea without specialist mathematics | [Plain-language introduction, examples and FAQ](docs/start-here.md) · [Glossary](docs/glossary.md) |
| Read the scientific proposal and inspect the equations | [Main preprint PDF](pdfs/Buhler-PT3.51-main.pdf) · [Extended technical theory](docs/theory.md) |
| Reproduce the mathematics or propose a physical test | [Numerical reproduction](results/README.md) · [Independent validation manual](docs/validation.md) |

## Download the research papers

- **[Main preprint (PDF)](pdfs/Buhler-PT3.51-main.pdf)** — the independent PT3.51 effective theory.
- [Mathematical Supplement A (PDF)](pdfs/Buhler-PT3.51-Supplement-A.pdf) — illustrative orientational partition derivation.
- [Mathematical Supplement B (PDF)](pdfs/Buhler-PT3.51-Supplement-B.pdf) — illustrative quantum rank-two operator derivation.

The [preprint and its two PDF supplements](pdfs/README.md) retain their [v3.51.2 build](https://github.com/Keyare/Buhler-PT/releases/tag/v3.51.2). The [Stark calculation](supplements/stark/README.md) is a separate addition to the repository in 3.52.0. See the [revision history](CHANGELOG.md) and [earlier archive](https://github.com/Keyare/Buhler-PT/releases/tag/v3.51.1).

## Technical abstract

PT3.51 asks whether an electrically prepared solid can control a directional statistical force by coupling to an independently maintained, nonequilibrium environment. The model represents the material response by a symmetric, traceless three-dimensional tensor and uses two independent scalar invariants to determine a two-state transition process. A signed force follows from a closed spatial integral of the state population against the state free-energy difference. The proposal differs from a scalar electric-pressure law: the order, depth, and orientation of the material's internal electrical state can matter even when the terminal electrical readings and total stored energy agree.

The central construction is the tensor-dependent effective spatial-loop force and its charge-order predictions. The theory also gives tests for charge retention, polarity, layer axes, interaction length, charge redistribution, and driven-state kinetics.

The mathematical results are reproducible consequences of specified assumptions, not evidence of an unidentified field. The physical carrier, material coupling, drive, momentum receiver, and absolute force remain unestablished. No measured anomalous force or historical experimental dataset is used or fitted in the independent preprint or core numerical verification. The separate microwave study tests a proposed emission spectrum against astronomical data.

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

See the dedicated [missing-field research and candidate-submission guide](docs/missing-field.md), [the full field-selection criteria](docs/theory.md#10a-the-missing-field-or-force-active-research-objective) for physical qualifications and the [validation manual](docs/validation.md) for tests. These are properties of the conditional model, not measurements of an identified field.

## Read and reproduce

| Material | Contents |
|---|---|
| [Preprint manuscript (LaTeX source)](manuscript/main.tex) | Standalone arXiv-style paper with author, numbered equations, results, figures, declarations, and bibliography |
| [Preparing the preprint](manuscript/README.md) | Build commands, submission checklist, authorship and license status |
| [Theory paper](docs/theory.md) | Definitions, physical assumptions, full equations, limiting cases, predictions, and scope |
| [Mathematical derivations](docs/derivations.md) | Step-by-step electrostatics, statistical kinetics and the geometric force law |
| [Mathematical supplements](supplements/README.md) | Separate, optional mathematical constructions, derivations, numerical results and their conditional tests |
| [Plain-language introduction and glossary](docs/start-here.md) | Model idea, examples, reader questions, and [definitions](docs/glossary.md) |
| [Exploratory geometry](docs/geometry-exploration.md) | Conditional spatial order and overlap calculations |
| [Stark quenching](supplements/stark/README.md) | [Eleven candidates and their analogs (CSV)](supplements/stark/candidates.csv), [particle and impulse calculation](supplements/stark/candidate.py) and [microwave comparison](supplements/stark/spectrum.md) |
| [Radio-frequency study](docs/rf-stack-control.md) | How drive timing and waveform symmetry affect the calculated response, with examples and tests |
| [Validation manual](docs/validation.md) | Ordered experiments, controls, independent parameter estimation, uncertainty, data schema, and rejection conditions |
| [Claim and evidence register](docs/claim-register.md) | Traceable statements, assumptions, evidence level and rejection criteria |
| [References](docs/references.md) | Independent scientific literature plus the publicly available starting-point recordings |
| [Reference-preserving verification](scripts/verify_reproduction.py) | Dependency-free Python numerical checks against immutable references; run from the repository root |
| [Reproduction program](reproduce.py) | Direct generator; use a disposable checkout to regenerate data and graphics |
| [Verification output](results/verification.json) | Preserved reference results for the conditional tests |
| [Native Python verification](pdfs/python-verification.json) | Executed all three programs and compared all values against their committed references |
| [Results and figure files](results/README.md) | Reproduction commands, CSV data, and figure index |

The two original mathematical supplements illustrate how a cubic invariant can arise under additional assumptions. The Stark study tests a possible source of order sensitivity. The physical interaction remains unidentified.

## Two defining predictions

### 1. Order can matter even when external electrical readings agree

The idealized A and B profiles below have the same total trapped charge, centroid, boundary fields and stored electric-field energy. Their internal fields are reversed in spatial order and sign. The model predicts opposite signed responses at zero applied bias, provided the external drive remains active. A symmetric profile C is predicted to give zero at that bias.

![Three matched internal field profiles](figures/profiles.svg)

The horizontal axis is position across an idealized material; the vertical axis is electric field divided by a reference field. A and B rearrange the interior while matching the specified overall electrical properties; C is symmetric. These are idealized inputs, not measured profiles.

![Calculated signed force as normalized bias changes](figures/bias.svg)

This plot varies the applied field while holding the geometry and model coefficients fixed. Positive and negative mean opposite force directions under the chosen sign convention; the vertical axis is a scaled, dimensionless model result, not newtons. A/B have opposite signs at zero bias; C has the predicted null there.

### 2. Material orientation can alter direction

With two differently prepared anisotropic layers, changing only the relative material-axis angle changes the tensor invariants and can reverse the sign. The example is not a universal angle rule and is not measured data.

![Calculated relative-angle dependence](figures/orientation.svg)

Here the angle between the modeled preferred material directions changes while the two response tags and other parameters are fixed. Crossing zero denotes a reversal in the calculated force, not proof that a particular material has this response.

## Validation status

| Claim | Status |
|---|---|
| Native Python verification and PDF compilation | Original PDFs and core calculations passed for revision 3.51.2. See [revision-specific record](pdfs/README.md) for the source and artifacts |
| Candidate 1151906 | Conditional sign reversal and symmetry null. The link to the two independent PT3.51 controls remains open. |
| Closed-loop force and symmetry conditions | Derived within the assumed open-system model |
| Electrostatic endpoint and charge-profile constraints | Derived for ideal planar geometry |
| Actual coupling between trapped charge and the proposed tensor | Hypothesis; measure independently |
| Actual nonequilibrium population and its rates | Hypothesis; identify and measure |
| Net measurable body force and its absolute magnitude | Unvalidated; must close momentum and energy balance |

**How to challenge the model:** reproduce the mathematics first. Then independently identify a candidate carrier and its response operator, calibrate the electrical profiles and transition rates without force fitting, and test frozen sign, null, magnitude, and reaction predictions using the validation manual.

This repository does not claim reactionless propulsion, unlimited energy, or verified performance in any apparatus. An internal force on a component is not a net force on the complete assembly. Public release of this research proposal does not presume endorsement by any researcher.

## Participate in the research

[Open an issue](https://github.com/Keyare/Buhler-PT/issues) to report a mathematical error, propose a candidate interaction or suggest a falsification test. See [the contribution guide](docs/start-here.md#how-to-contribute) for the information that makes a proposed test or field useful. Negative or inconclusive results are welcome.

## Citation, disclosures, and access

Use [CITATION.cff](CITATION.cff) for citation metadata. The complete mathematical model, deterministic simulation code, numerical results, and validation protocols are provided in this repository. No human or animal participant data, external funding, or competing interests are declared. ChatGPT assisted with literature retrieval, derivation, numerical implementation and manuscript preparation. The author should review the complete draft before formal submission. Licensing remains undecided; public access does not imply a license grant. No DOI or arXiv identifier has been issued.
