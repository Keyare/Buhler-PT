# Numerical results

Model PT3.51 · repository revision 3.51.2

The core and optional supplementary datasets are synthetic predictions, limiting checks or algebraic verification results. They are not observations. The separate [public comparison ledger](../docs/comparison-data.md) consists of descriptive inventor-reported values and is not a fitting or calibration dataset.

## Reproduction and verification

From the repository root, with Python 3.10+:

    python --version
    python scripts/verify_reproduction.py
    python scripts/verify_model_structure.py

To write an optional verification report, replace PATH with a report filename:

    python scripts/verify_reproduction.py --report PATH

Use the reference-preserving verification wrapper when checking the prior core and optional mathematical supplement outputs. It runs the calculations and compares them with the **immutable committed reference data** using documented tolerances, rather than overwriting those reference files. The structural model checks address additional mathematical invariance and consistency conditions. See the [claim and evidence register](../docs/claim-register.md) for the scope and limitations of each result.

Revision 3.51.1 was executed natively on the identified GitHub Actions runner and remains archived in the [v3.51.1 prerelease](https://github.com/Keyare/Buhler-PT/releases/tag/v3.51.1). Consult the [build record](../pdfs/README.md) and [structural checks](model-structure-verification.json) for revision 3.51.2-specific execution provenance; prior successful runs cannot certify subsequent changes.

The dependency-free direct core generator, `python reproduce.py`, creates or overwrites its CSV, JSON and SVG outputs alongside itself. In a disposable checkout or copy, the separate optional generators may be run with `python supplements/rotor/reproduce_rotor.py` and `python supplements/quantum/reproduce_quantum.py`. No random seed or external dataset is needed for the core mathematical examples. Minor floating-point differences across platforms are expected.

## Core reference files

| File | Description |
|---|---|
| [verification.json](verification.json) | Preserved reference checks: rate consistency, matched profiles, spatial convergence, analytic limit, curvature inequality, retention, RF phase null, angle, near-field comparator |
| [profile_fields.csv](profile_fields.csv) | Three idealized equal-energy internal field profiles |
| [profile_bias.csv](profile_bias.csv) | Full leading-cubic-model normalized force versus normalized applied field for A/B/C |
| [orientation.csv](orientation.csv) | Signed orientation curve at fixed synthetic tags |
| [charge_ratio.csv](charge_ratio.csv) | Weak-response factor and full synthetic force at fixed idealized total field energy |
| [retention.csv](retention.csv) | Weak/full model force decay under a common exponential charge lifetime |
| [measurement-template.csv](measurement-template.csv) | Empty data schema for a future physical study; not generated or populated with observations |

## Geometry exploration — separate conditional model extension

Run the reproduction program in an explicitly selected output directory (replace PATH with a directory path):

    python scripts/reproduce_geometry.py --output-dir PATH
    python scripts/reproduce_geometry.py --output-dir PATH --verify

[Full screen](geometry-screen.csv) · [Best refined candidates](geometry-best.csv) · [Sensitivity](geometry-sensitivity.csv) · [Verified study record](geometry-study.json)

See [geometry exploration](../docs/geometry-exploration.md) for the inputs, search domains, numerical methodology and output index; [geometry graphic](../figures/pt351-plate-configuration-guide.svg) for the visual explanation. These are best sampled dimensionless results under stated assumptions, not physical plate dimensions, newton-scale predictions, or universally optimal configurations. The [separate source ledger](../docs/comparison-data.md) is not used to infer force in SI units or calibrate the geometry search.

The extended geometry calculation distinguishes additional weighting and fixed-span controls from simply adding modeled sites. Refer to the [geometry supplement's expanded methods and output index](../docs/geometry-exploration.md) for its declared span and structural-weight definitions. [Extended complete grid](geometry-extended-screen.csv) · [Extended best candidates](geometry-extended-best.csv) · [Extended sensitivity](geometry-extended-sensitivity.csv) · [Study record](geometry-extended.json)

The separate extension can be regenerated without replacing the original references:

    python scripts/reproduce_geometry_extended.py --output-dir PATH
    python scripts/reproduce_geometry_extended.py --output-dir PATH --verify

## RF exploration — separate finite-rate model extension

With a suitable Node.js installation, run from the repository root (replace PATH with a directory path for separately generated files):

    node scripts/reproduce_rf.mjs --output-dir PATH

See the [RF supplement](../docs/rf-stack-control.md) for the local waveform model, assumptions, dynamical response, comparison outputs and validation tests. Relevant outputs:

| File | Interpretation |
|---|---|
| [rf-control.json](rf-control.json) | Assumptions, static and periodic-response calculations, frequency/phase comparisons, convergence and checks. The matched-average electrical-state comparison is identified by the `matchedMeanTagProxy` key; it is **not** equality of independently measured stored energy or power. |
| [rf-joint-screen.csv](rf-joint-screen.csv) | Joint configuration screen under declared model parameters; not hardware operating limits. |
| [rf-sensitivity.csv](rf-sensitivity.csv) | Sensitivity of conditional model results to varied parameters; not experimental uncertainties. |
| [rf-retention.csv](rf-retention.csv) | Retention-control model results; no physical lifetime or drive-off thrust is established. |

A separate quasistatic waveform-symmetry example tests a reflection-even control and a time-asymmetric waveform with otherwise comparable means. It demonstrates the need for an exchange-symmetric joint waveform distribution for the all-phase null, not a physical RF operating prescription. Generate its separate outputs in a fresh directory:

    python scripts/reproduce_asymmetric_rf.py --output-dir PATH
    python scripts/reproduce_asymmetric_rf.py --output-dir PATH --verify

| File | Interpretation |
|---|---|
| [rf-asymmetric.json](rf-asymmetric.json) | Defined waveform examples, quasistatic exchange-symmetry/null checks and conditional numerical results |
| [rf-asymmetric.csv](rf-asymmetric.csv) | Synthetic waveform/phase response data |
| [rf-waveform-structure.json](rf-waveform-structure.json) | Independent implicit-midpoint temporal check of selected high-response samples, with peak-tag, local-rate and fast-limit diagnostics |

The independent time-integration audit is reproducible with `python scripts/verify_rf_waveform_structure.py`; it verifies numerical behavior of the declared ODE, not a separate physical field model.

The synthetic finite-rate results do not identify an operating RF frequency or a physical force normalization. A force ratio depends on its specified static reference and assumptions; it is not a universal multiplier, a measured force, or demonstrated efficiency.

## Figures

The core numerical SVG figures are generated by the Python script. The concept diagram and validation roadmap are qualitative schematics. The geometry and RF figures are separately scoped model visualizations.

| Figure | Source or interpretation |
|---|---|
| [Model components and system boundary](../figures/concept.svg) | Explanatory schematic |
| [Matched internal profiles](../figures/profiles.svg) | profile_fields.csv |
| [Force vs bias](../figures/bias.svg) | profile_bias.csv |
| [Relative axes](../figures/orientation.svg) | orientation.csv |
| [Charge retention](../figures/retention.svg) | retention.csv |
| [Validation roadmap](../figures/validation-roadmap.svg) | Proposed evidence and test stages; not experimental results |
| [Geometry graphic](../figures/pt351-plate-configuration-guide.svg) | Separate model search and geometry explanation |
| [RF response grouping](../figures/rf-stack-control.svg) | Conceptual grouping, not a wiring diagram |
| [RF charge modulation](../figures/rf-charge-modulation.svg) | Synthetic local response-tag waveforms |
| [RF phase frequency](../figures/rf-phase-frequency.svg) and [phase control](../figures/rf-phase-control.svg) | Normalized signed response curves under declared assumptions |
| [RF retention control](../figures/rf-retention-control.svg) | Conditional finite-rate retention-control model |
| [Asymmetric RF waveform](../figures/rf-asymmetric.svg) | Conditional quasistatic waveform-symmetry example, not measured RF force |

The separate illustrative mathematical derivations and their outputs are indexed in the [supplements](../supplements/README.md).

See the [independent validation manual](../docs/validation.md) before interpreting or attempting to test a physical prediction. Report any discrepancies with the precise source commit, numerical inputs and observed error using the [review/contribution path](../docs/start-here.md#how-to-contribute).
