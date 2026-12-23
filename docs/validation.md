# Independent validation manual

## What would constitute success?

The hypothesis has three distinct levels. A mathematical demonstration verifies equations, not a physical mechanism. A conventional laboratory analogue may verify the statistical-force structure but not establish the proposed electrically controlled carrier. Only a controlled experiment that measures the material coupling, driven medium, force magnitude and reaction independently can validate an implementation of PT3.51. Failure of a specified branch under its stated premises is informative; endlessly changing the unmeasured coupling after observing force is not.

The suggested physical experiments below are **research protocols for appropriately equipped, qualified laboratories**, not construction instructions. Work with charged dielectrics, vacuum equipment, optical sources, radio-frequency equipment and stored electrical energy requires institutionally approved equipment, risk assessment, procedures and trained operators. The synthetic charge patterns are mathematical targets, not instructions for injecting charge or selecting a voltage. Use the simulation program if the necessary lab and safety controls are unavailable. No required physical apparatus has yet been established.


## Validation roadmap

![Validation roadmap: verify mathematics, characterize preparation and candidate response, freeze predictions, compare blinded forces, close energy and momentum accounts, then replicate](../figures/validation-roadmap.svg)

1. **Mathematical verification:** reproduce the stated computational results and symmetry checks.
2. **Precursors and candidate characterization:** establish measurable electrical profiles and instrument limits, identify a candidate interaction, and determine its material coupling, state dynamics and rate/force scales independently. Some precursor work can proceed before a carrier is identified.
3. **Discriminating experiment:** freeze a signed prediction and its uncertainty, then measure only with blinded controls and matched configurations.
4. **Independent replication:** account for reaction and energy, retain and report negative outcomes, and have another laboratory reproduce the result.

If a candidate carrier is not yet identified, useful preliminary work includes checking the charge-depth preparation and matching, documenting sensor sensitivity and parasitic couplings, testing the deterministic mathematics against an independent implementation, and measuring real dielectric frequency response. None of those steps alone validates the proposed force. The roadmap is an evidence sequence, not an assertion that a specific facility or device exists.

The initial physical research can follow several lines of investigation without presupposing the carrier. Once a particular implementation is claimed as a test of PT3.51, freeze its measurable interpretation and domain.


## Stage 0 — Reproduce the mathematics

1. Clone the repository or download its source. Install Python 3.10 or newer. No third-party packages are required.
2. From the repository root, run:

       python scripts/verify_reproduction.py
       python scripts/verify_model_structure.py

   The verification wrapper checks historical immutable references; an optional `--report PATH` saves a separate verification report. See the [results index](../results/README.md) for this revision's command details and isolated geometry/RF reproductions.

3. Check the verification outcomes against the preserved [core reference report](../results/verification.json) and [revision-specific build record](../pdfs/README.md); verify matched total charge, field energy and endpoint fields independently by summation.
4. Use a disposable checkout for direct generators (including `python reproduce.py`) or locally edited experiments because they can overwrite generated reference files. Double the number of spatial intervals and increase the integration margin in that local copy. Check that normalized forces converge and that symmetry nulls tend to numerical roundoff. Compare with an independent quadrature of $`-\oint p\,dw`$ and, by integration by parts, $`+\oint w\,dp`$.
5. Verify the three-reading inequality for independently selected positive coefficients only when all its premises hold. Test counterexamples with moving charge profiles or a changed gate to demonstrate the scope, not to tune the model.

**Expected checks:** the A/B mirror has opposite force, C has zero at zero bias, and drive-off and equal-tag controls are numerical nulls. Failure of a numerical assertion requires debugging or revising the mathematics before moving to experimental claims.

### Independent precursor checks before a field is identified

These checks can proceed without making a PT3.51 force claim; stop any extrapolation from their results to absolute thrust until the corresponding coupling has been identified.

| Precursor | Measure and compare | What it establishes |
|---|---|---|
| Charge-state measurement | Compare independently calibrated depth-profile reconstructions, electrode charge, terminal voltage, and retention over time. Demonstrate repeatability and spatial resolution with known or otherwise characterized preparations. | Electrical input to a later model is measurable; no carrier implied. |
| Geometry and preparation | Record actual site candidates, electrode/dielectric geometry, charge order, material axes, relative spacing, repeatability and losses. Test whether equal-overall-property preparations can be assembled and verified. | Geometry and matching constraints; no interaction-length calibration or thrust prediction yet. |
| Instrument false-positive map | Characterize inactive fixture and instrument response to voltage/current/RF leakage, temperature, vibration, pressure and support/cable configuration using approved calibration procedures. Define minimum resolvable signed contrasts and drift. | A control/equivalence budget for a future force test, not detection of an anomalous channel. |
| Dielectric frequency response | Measure complex electrical transfer functions, dissipation and actual local fields/phase across the instrument's calibrated band. Compare independently measured response with terminal readings. | Relevant electrical preparation and artifact characterization; no hidden-field rate or force scale. |

## Stage 1 — Identify and characterize a real physical interaction

Before attributing a force test to an identified implementation of PT3.51, identify a **candidate carrier** and a concrete material-sensitive response operator. Exploratory force measurements may characterize backgrounds or generate hypotheses, but they do not calibrate an unidentified carrier or independently validate the proposed magnitude. This is the major unresolved prerequisite; neither the theory nor any of its charts identifies such a carrier. The following checklist concerns verification of a sufficiently developed candidate. Where a candidate requires a different effective model, document it as a separate variant with its own quantitative verification and falsification criteria.

1. State what the carrier is, the relevant physical degrees of freedom, microscopic interaction Hamiltonian, governing equation or other explicitly defined dynamical framework (when available), and its predicted spatial range, symmetries and propagation behavior. A known externally supported driven medium can be an analogue; do not relabel it as a new field.
2. Identify observable states plus and minus, how they are prepared and detected, their conditional mixing time, and means of separately varying two invariant controls. Establish a calibrated map from a real tensor observable to the hypothesis's dimensionless $`H`$; measuring an ordinary dielectric constant alone does not establish that map.
3. Establish the coupling of ordinary polarization and/or measured trapped charge to $`H`$. Define $`E_{\ast}`$ before the experiment; its numerical convention can be arbitrary but cannot be adjusted after observing force. Estimate $`A_0,\chi_i,\ell`$ from independent spectroscopy, spatial correlation, response measurements and geometry. Check whether the exponential kernel and quadratic tag law fit within measurement uncertainty. If a different constitutive law is required, label and freeze a new variant.
4. Identify external reservoir density or equivalent spectral normalization, energy scale $`\Theta`$, mechanism of maintaining population drive, thermal state, physical momentum sink, and how it responds to source displacement. Demonstrate that the proposed reservoir is not just part of a mechanically co-moving assembly.
5. Bound background forces using ordinary electrostatics, magnetic coupling, radiation momentum, thermal expansion, convection/residual gas, fixture interactions and pressure-dependent effects. Take explicit measurements rather than assuming shielding excludes every mechanism.

**Go/no-go:** if a carrier or its independently calibrated coupling cannot be identified, report the hypothesis as unvalidated. Do not invent numerical material constants, infer an unobserved spectrum from a force alone, or claim an experimental null falsifies all unspecified carriers. Once a concrete implementation is frozen, its predictions can be rejected.

## Stage 2 — Calibrate charge state before measuring force

This stage tests the charge-distribution premise without reference to any claimed force.

1. Select well-characterized dielectric specimens whose reversible polarization, geometry, permittivity, conductivity, and charge storage can be determined independently. Record thickness maps, electrode geometry, temperature, humidity, material lot, and prior preparation. Use one matched fixture and specimen family.
2. With the lab's approved preparation method, produce a range of measurable depth profiles. Measure the signed charge profile $`\rho_t(z)`$ independently of force; calibrated pulsed electro-acoustic profiling is one established approach when its spatial resolution is adequate [4–6,11]. Use the current appropriate calibration procedure for the instrument; the published IEC technical specification describes a PEA calibration method [11].
3. Determine the effective spatial resolution, decomposition of electrode and internal contributions, baseline, attenuation and uncertainty. Test that the measurement itself does not change the preparation; if destructive, use documented replicate specimens and quantify matched-preparation variability.
4. Measure the dielectric permittivity and both electrode charges separately. Integrate the depth profile to calculate $`S,M`$ and stored field energy under the ideal planar model. Solve the actual multidimensional electrostatic boundary-value problem if the approximation is inadequate. Compare reconstructed fields and terminal voltage against independent readings.
5. Identify matched A/B/C candidate states with equal total charge, first moment, energy and boundary readings within predetermined uncertainty bands. The analytic five-interval construction is a **target symmetry**, not a requirement to manufacture exactly four charge sheets.
6. Verify preparation at each bias and characterize its time dependence. Distinguish a floating isolated state from a verified zero-voltage clamp. Do not assume that removal of supply means zero electric field inside the dielectric.

**Falsifiable premise:** for a specific calibrated implementation, if the material response is not consistent with the proposed even-in-local-field tag and structural tensor within declared uncertainty, reject that constitutive branch. If comparable charge states cannot be realized or independently measured at the required resolution, the matched-profile force test is inconclusive, not positive or negative evidence of the interaction.

For charge-profile calibration, see Huang et al. (2014), [Calibration of pulsed electroacoustic method considering electrode–dielectric interface status and porosity](https://doi.org/10.7567/JJAP.53.106601). Electrode/interface contact, acoustic propagation and porosity can cause profile reconstruction errors. Deconvolve electrode and image-charge peaks where supported; quantify acoustic attenuation, dispersion, interface contact and spatial resolution, and validate against electrode charge and dielectric/trap measurements. Do not identify reversible polarization-bound charge and trapped injected charge solely from one depth trace.

Independent controlled force studies useful for designing apparatus controls include [Tajmar and Schreiber (2020), Journal of Electrostatics 107, 103477](https://doi.org/10.1016/j.elstat.2020.103477) and [Tajmar et al. (2024), Scientific Reports 14, 19427](https://doi.org/10.1038/s41598-024-70286-w). Their steady-field tests provide comparison methods, limits and instrument/control lessons under their specific tested conditions. They do not test every possible retained-charge or externally driven implementation of PT3.51, identify its carrier, or select which physical framework is admissible. Use such studies for experimental discrimination, not as assumptions of the model.

## Stage 3 — Measure the population Hamiltonian and driven kinetics

The main tests below require independently measured effective quantities and do not assume either of the additional constructions in the [mathematical supplements](../supplements/README.md). Those constructions have separate, conditional tests.

### T1. Effective gap independently calibrated

1. Independently calibrate $`H`$, the sector free-energy difference or equilibrium log odds $`w`$, and any field-independent baseline offsets. Do not fit the gap to the force data.
2. Measure realizable positive and negative $`v`$ at varied $`u`$, including $`v=0`$. Test $`w=Gv`$ in its stated leading-response regime and estimate $`G`$ from those data.
3. Hold out further states and test the measured signed gap and uncertainty against the frozen coefficient. If a different gap law is needed, specify and test it as a declared variant.

**Expected:** The specified leading gap follows the sign and value of $`Gv`$ within its calibrated domain; departure rejects that gap ansatz in the tested regime. This test identifies no microscopic mechanism by itself.

### T2. Rate gate, drive, and relaxation

1. Use the independently identified channels to prepare and monitor the two-state population at several calibrated $`u,v`$ values. Estimate channel-resolved forward/backward rates with an appropriate time-resolved measure; merely fitting a total relaxation time does not identify four rates.
2. Establish stationary rates separately for each drive configuration, including sign reversal and removal. Fit $`k_0,\beta,\delta`$ using the **rate data only**. Compare the independent rate ratios to $`w+2a\delta`$, and the summed log odds to $`w+b(u)`$.
3. Measure transient relaxation after small changes; compare with predicted $`\tau_p`$ under fixed conditions. Check stationarity and drive-off equilibrium, repeated after sufficient relaxation.
4. Calculate signed cycle current $`J_+`$ and the affinity from measured rates, then compare to independently measured energy supplied and dissipated. Where common thermal local detailed balance is applicable, verify its positive dissipation requirement.
5. Make a holdout list of rate configurations, predicting occupations, relaxation and drive-off nulls before acquiring that list.
6. For the stationary thermal branch only, independently verify fixed background rate scale, affinity and energy scale before comparing response-induced local dissipation with its no-response reference. Check the stated upper bound on the cycle-current dissipation and the nonpositive excess when integrated over the same finite active region. Record the total supplied power and losses separately: background subtraction cannot establish energy production, and the stationary bound does not apply to time-dependent RF, changing drive or other unverified conditions.

**Expected:** independently measured stationary occupation and affine ratios agree; positive-rate dynamics relax to their stationary state, and no equilibrium circulation survives. If no such driven cycle is measured, the physical two-channel realization is not supported. A force alone cannot identify the rate law.

## Stage 4 — Freeze a force prediction in SI units

Using the Stage 1–3 independent data, publish a timestamped prediction table for the geometries below **before** measuring the corresponding forces. State the exact theory branch, site weights and continuum/discretization convention, which scale combinations are independently identifiable, including $`w`$, measured $`H(z)`$, $`p(z)`$, density normalization, active area, energy scale, and response length. Decide whether the stationary approximation is physically justified (compare intrasection relaxation, $`\tau_p`$, external transport, preparation drift, and source-motion times). If it is not, solve a separately specified dynamic model or postpone the comparison.

Propagate uncertainty from the depth inversion, fitted population/rate parameters, temperature, active geometry, and the independently established pressure scale. An independent prediction in newtons is

```math
F_{\rm pred}=-\rho_{\rm ext}\Theta A\oint p\,dw.
```

The absolute scale must not be obtained by forcing this equation to reproduce the force data. The normalized response and the absolute normalization should be tested separately. If the scale cannot be independently measured, label the test sign/null-only and do not claim magnitude prediction. Preregister a reasonable uncertainty model, including calibration correlations. Do not change signs, geometry, model branch or unknown parameters after unblinding.

### Preregistration and uncertainty plan

Freeze the following in an immutable timestamped record before acquiring the confirmatory force dataset. Keep exploratory and confirmatory datasets distinct. When a model is revised after unblinding, test the revised version using new independently prepared, blinded holdout conditions.

| Record | What to specify |
|---|---|
| Model and calibration | Exact commit, variant, parameter estimates from non-force measurements, operating regime, geometry, model equations, sign convention and predicted observables; include calculated uncertainty and numerical integration/convergence. |
| Held-out contrasts | Which configurations are used for calibration, which are held out, one or more primary signed comparisons, null equivalence margins, predicted magnitudes or sign-only classes, and secondary exploratory analyses. |
| Design and analysis | Independent preparation as the experimental replicate; randomized sequences, blinding, sample-size/power or resolution rationale, stopping rule, treatment of drift and temporal correlation, missing-data rules, predefined exclusions and multiplicity handling. |
| Calibration and error budget | Instrument calibration, repeatability, mounting/alignment, environmental effects, common and independent uncertainties, covariance or sensitivity analysis, and margins for alternative artifact signals. Report measurement and model-prediction uncertainty separately and jointly where appropriate. |
| Decision rules | Explicit pass/reject/inconclusive rules per frozen hypothesis; require adequate resolution for both nonzero contrasts and symmetry nulls. Report effect estimate, signed units, uncertainty, confidence or credible interval and all relevant raw data. |

For uncertainty reporting, an independent methodological reference is the [JCGM Guide to the expression of uncertainty in measurement (JCGM 100:2008)](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6). It provides a framework for defining the quantity being measured and handling uncertainty components, not evidence for the proposed response. See also [NIST Technical Note 1297 (Taylor and Kuyatt, 1994)](https://www.nist.gov/pml/nist-technical-note-1297/nist-guidelines-evaluating-and-expressing-uncertainty-nist-measurement).

Declare the required resolution before testing. A result is not a validated null merely because a difference is statistically nonsignificant. If the interval is too wide to discriminate the frozen prediction from zero, comparator effects or a protocol violation, classify it as inconclusive. If independent calibration is inadequate, do not use measured force to tune the absolute scale and then call that same force a validation.

## Stage 5 — Force tests and apparatus controls

### General protocol for each test

1. Define the complete system boundary: device, electrodes, supply if co-mounted, fixture, enclosure, independently supported reservoir, and instrumentation. Determine what the force sensor actually measures and establish how internal stresses are excluded from a net body-force claim.
2. Calibrate the signed force and torque sensors with traceable known disturbances over the relevant band, including drift and cross-axis response. With the equipment in its final configuration, measure an inactive specimen, matched dummy, and known conventional force control. Track fixture and shield forces, residual gas/pressure where relevant, magnetic field, vibration, temperature, moisture, leakage and all energy supplies.
3. Prepare specimen conditions and verify the charge profile and candidate-state measurements. Randomize measurement order using concealed labels independent of the force analyst. Include repeated independent preparations and, where feasible, distinct instruments or laboratories. Define repeat count and detectable contrast from a pilot noise/calibration study, not a fixed sample count chosen after inspection.
4. Measure signed force after population equilibration and while the charge state is stable. Log time-resolved raw readings, calibration and all covariates. Keep data from failed or null trials and describe exclusions based on preregistered instrument/status criteria, not force sign.
5. Unblind only after signal processing, baseline, filter settings, model prediction, uncertainty and exclusion rules are frozen. Compare each predicted contrast with the signed measurement and report estimates with intervals and residuals.
6. Repeat with physical inversion and with the external receiver/support monitored independently. Change external boundary conditions in controlled ways and compare to conventional force calculations. A difference that vanishes under controlled isolation of a fixture may identify an apparatus effect rather than a new interaction.

### T3. Matched interior order at fixed boundary readings

Use the verified A/B/C preparations from Stage 2, randomized within the same geometry. At clamped zero applied bias the model predicts A and B of opposite sign and C zero. If the bath drift is negligible, measure both applied bias signs as well. At a matched $`|x|`$, form

```math
\mathcal C(x)=\frac{F_A(x)+F_A(-x)-F_B(x)-F_B(-x)}4.
```

At zero this is half the signed A-minus-B difference. The contrast cancels a common offset and an identical two-face response. It does not cancel all environmental differences; verify matching external stresses and profile measurement. The preparation labels must stay hidden from the analyst until calibration is frozen.

**Decision:** a resolved predicted contrast is an interior-order signal, not by itself evidence of new-field coupling. A result consistent with zero with uncertainty substantially smaller than a frozen nonzero prediction rejects the specific implementation in that regime. A sign contrary to the frozen prediction rejects its signed response, subject to validated convention and controls. Failure to match fields, profiles, or direction is inconclusive.

### T4. Bias curvature and the two-face symmetry point

With verified unchanged charge profile and equal response sites, schedule a randomized grid around the independently derived $`x=-M`$. The full stationary two-face model is odd around this center; record the sign zero within the combined uncertainty on $`M`$ and bias. In the weak-amplitude regime compare the local slope and negative curvature branch with the analytical polynomial and full integral. Use repeated matched preparations to test profile stability instead of equating slow-sweep history with fixed state.

**Decision:** reject the fixed two-face variant if a stable profile gives the wrong symmetry point or curvature beyond uncertainty in the valid regime. A systematic need for interior sites is a reason to test the separately specified full spatial model, not to change the fixed variant after unblinding.

### T5. Retention and rapid polarity change

Use the same preparation and validated state readout. In one defined condition with maintained external drive, collect $`F_+,F_0,F_-`$ at matched applied biases and a verified clamp, allowing sufficient population settling without meaningful charge redistribution. Use reversed randomized sequences on independently matched preparations to estimate history bias. Apply the difference inequality only in the declared two-face rising regime. Separately track the profile and predicted force as a function of time at clamped zero bias; compare decay to measured $`\tau_q`$ when common exponential charge decay holds.

Perform equivalent measurements with a genuinely disconnected/floating supply and, independently, with the actual external state drive removed. Monitor terminal voltage, charge, rates, and state relaxation in every case. The hypothesis predicts a stationary null after the only external drive is removed, even if charge survives. It allows force retention only when the relevant nonzero drive and asymmetric electrical state persist. Fix the time-window criterion before measurements.

**Decision:** sustained force after verified equilibration with $`\delta=0`$ conflicts with this driven mechanism; look for background forces or a different independently evidenced drive. A mismatched decay alone may indicate nonuniform trap kinetics; apply the predicted exponential only after verifying its premises.

### T6. Layer-axis angle, spacing, and charge ratio

Construct independently verified conditions with anisotropic response sites and different calibrated tags. Measure each material's axis and charge state separately; changes of mechanical geometry are not allowed to masquerade as rotation of the material tensor alone.

1. Vary the relative axis angle while holding tags and other geometry fixed. Include the predicted sign-transition regions from the independently computed curve, common rotation, reversing relative-angle sign, and a 180° flip of one axis. Repeat with exchanged tags and with identical tags.
2. Vary overlap/spacing independently; measure $`\ell`$ using non-force data. Compute the signed curve from the same frozen kernel rather than assuming force grows with proximity or number of layers.
3. Where two cells are independently addressable and have a common verified linear relation between charge and field, vary the charge ratio at fixed total electric-field energy. Include equal charge as a null. Compare to the full integrals and the weak-response ratio limit; measure energy expenditure instead of treating ratios as efficiency.
4. Compare aligned stacks and different spacings to separate additive independent responses from cross-cell interactions. Distinguish unchanged span and total structural site weight from adding physical material; vary numerical discretization of an unchanged specimen without increasing total physical weight, and test convergence before interpreting layer-count scaling. Control external supports and dielectric/fringing fields; simple layer-count scaling does not identify an external interaction.

5. Test plate/response-site parity as a **separate ordering contrast**, not a blanket odd-versus-even rule. Define beforehand how the modeled low/high response tags correspond to the realized physical elements. Select matched even and odd configurations, including a symmetric odd example, an asymmetric odd example, symmetric equal-tag controls, complete pairs, and order-reversed configurations. Compare within declared energy/proxy, end conditions, interaction area, and geometry groups. A comparison that necessarily changes element count, electrical preparation, stored energy or spacing is a distinct contrast; record these changes and calculate its own signed prediction. Include add-one and remove-one configurations with controlled endpoint preparation where feasible. Freeze model predictions for every configuration before force measurement.

The [separate geometry exploration](geometry-exploration.md) proposes dimensionless layout hypotheses, not a fabrication prescription. Parity alone does not imply direction, a universal optimum or a fixed force multiplier.

**Decision:** a valid physical mapping that fails the signed angle curve or symmetry controls rejects that calibrated branch. A measured direction change induced only by altered fixture or charging is not a material-axis test. A favorable relative ratio is not a prediction of absolute force or improved efficiency.

### T7. Finite-frequency and phase null

1. Use measured local fields and state rates, not just source voltage or nominal phase. First establish two symmetric identical sites with equal tag amplitudes and offsets, quasistatic relative to relaxation, otherwise matched preparation and fixed drive. Verify that the joint waveform distribution over a cycle is exchange-symmetric, such as identical sinusoidal/reflection-even waveforms shifted by phase; equal amplitudes or equal means alone do not establish that condition.
2. Test a frozen set of phase lags for those exchange-symmetric quasistatic waveforms; compare cycle-averaged signed response to the predicted scoped all-phase null and characterize frequency-dependent ordinary forces and pickup. Separately test calibrated time-asymmetric waveforms with broken joint exchange symmetry; compute their own frozen quasistatic prediction rather than requiring a null, and distinguish waveform asymmetry from finite-rate lag.
3. Independently vary amplitude asymmetry, DC offset and frequency. For nonquasistatic cases integrate the measured master equation with specified phase and independently tested population dynamics. Record the actual drive dissipation, power, reaction, harmonic content, and matched mean/RMS electrical preparations.
4. Remove the measured RF drive or gate separately from stored charge if they are experimentally separable, then observe relaxation.
5. Characterize actual local waveforms, phase transfer, harmonics, reflected/accepted power and electrical cross-coupling with calibrated instrumentation. Monitor temperature gradients, dielectric losses, leakage current and changes in retained charge. Use independent phase-reversal and frequency order randomization to account for settling and history effects. Independent technical background on characterization is Geyer and Krupka (2001), [Microwave Dielectric Property Measurements](https://www.nist.gov/publications/microwave-dielectric-property-measurements); it does not identify the hypothetical coupling.
6. Establish separately calibrated RF-artifact controls with the complete instrument configuration: a representative inactive or matched dummy load, RF off/on controls, measurements of pickup and rectification in instrumentation, changes in cable feedthrough/support loading and external coupling, thermal-cycle comparisons with monitored temperature, and checks of emitted momentum and grounding/shield reaction. Do not assume a shield eliminates every alternative source. Quantify phase-dependent pickup as a possible signed signal rather than relying on subtracting a single uncontrolled baseline.
7. Compare static and RF-driven states at independently verified electrical preparation and known RF power, reporting a mean-state proxy distinctly from actual stored energy and losses. Include both moderate and strong static charge imbalance and hold out phase/frequency combinations. The RF extension's 1.870× sinusoidal and 5.210× bichromatic illustrative ratios each use their own moderately imbalanced static baseline; the 2.684× bichromatic case uses its own strong-imbalance baseline. They are not targets in newtons or universal gains. Test local harmonic content, phase, peak values and actual power rather than matching only mean tags. See [the time-dependent extension and its separate predictions](rf-stack-control.md).

**Decision:** a resolved quasistatic mean force that conflicts with the exchange-symmetric waveform null, after verified geometry, local waveform symmetry, equilibration and instrument controls, rejects that scoped prediction. A nonzero mean is not itself contrary to the model under broken exchange symmetry or finite-rate following; it requires a separate frozen waveform/dynamic calculation, independent calibration and source/reaction accounting.

### T8. Distinguish a conventional thermal near-field channel

For a specifically identified passive, linear, near-equilibrium two-body nonreciprocal thermal channel, measure $`\gamma,\kappa_T`$ and $`a_T`$ in the same geometry, state, temperature, and calibrated response definitions. Reverse the relevant in-plane bias and temperature difference with fixed mean temperature according to the actual system's symmetries. Compare the odd-odd stationary contrast to the same-kernel bound $`Ta_T^2\le\gamma\kappa_T`$. Scalar heat flow and far-field optical contrast measured on another device do not supply this signed response.

If testing the ideal depth filter from the mathematical appendix, use matched weak perturbations on identical layers and separately vary receiver gap by $`2h`$. Form the four signed N/D contrasts under comparable conditions and check the broadband null. First measure any changes in spectra, attenuation, multiple scattering, and ordinary boundary forces. Failure under its verified premises rejects that ideal filter, not all thermal force mechanisms.

This is a comparator, not a substitute for T1–T7 or proof of the PT field. For an actual electromagnetic channel, close reaction and supplied heat with the separately supported counterpart and the environment.

## Stage 6 — Whole-system momentum and energy closure

Even a convincing interior-order force contrast is insufficient to establish physical propulsion or a novel field. A complete accounting is required.

1. Identify the direction and location of the reaction predicted by the real candidate carrier. Extend independent sensors to receiver, shielding, frame and supports as appropriate. Monitor emitted radiation and other momentum-flux channels and estimate change in field momentum using the candidate's stress tensor.
2. Test a stationary condition and, where safe and suitable, an independently controlled displacement/velocity regime with measured force. A static force is not a work or power measurement.
3. Compare integrated device momentum change to equal and opposite receiver/field momentum change plus measured boundary flux and external support forces. Compute uncertainty of the full residual, including sensor calibration correlations.
4. Measure electrical, thermal, optical, and other source energies, stored-energy changes, heat losses and mechanical work. Specify a finite driven region, its background power with the prepared response absent, and its independently measured change. The stationary fixed-parameter thermal branch bounds local dissipation by that background reference; this bound is not a total-device energy estimate, nor a bound for RF or other time-dependent drive conditions. Test source depletion/replenishment and candidate carrier stability. Evaluate whether the claimed pressure and interaction can be sustained under independently measured bounds.
5. Repeat in a genuinely independent setup with the same frozen parameters or clearly declared independently measured geometry changes.

**Acceptance:** the particular physical realization must pass its predeclared state/operator tests; signed, null and absolute-force predictions on conditions not fitted to force; conventional-force controls; and momentum/energy balances consistent with conservation. If no external reaction is established or the measurement uncertainty cannot distinguish expected force from ordinary artifacts, keep the result provisional. Never call a missing reaction proof of a new field.

## Separate comparison with public force reports

If a specific implementation is eventually independently calibrated and force-tested, compare its documented measurements with other apparatus results only under defined comparable conditions. The [public report ledger](comparison-data.md) preserves five descriptive inventor-reported force readings outside the core proposal. These lack independently established matching, raw records and uncertainty estimates in this repository. Do not treat a descriptive average as a standard plate calibration, infer an unidentified carrier from that average, or multiply reported force by synthetic geometry/RF ratios.

## Data record and analysis checklist

Use one row per force sample or synchronized sample group. Keep larger raw profile, spectroscopy and calibration records by immutable file identifiers. An empty template is included in [results/measurement-template.csv](../results/measurement-template.csv). At minimum record:

| Group | Required fields |
|---|---|
| Provenance | run and blinded specimen ID, UTC time, operator, independent preparation ID, calibration IDs, version/hash of frozen prediction |
| Electrical | signed terminal voltage and current, electrode charges, depth-profile reference, $`S,M,x`$, $`E_{\ast}`$, clamp/floating state, stored-energy estimate and uncertainty |
| Material | layer positions/angles, actual site mapping and charge order (including parity/end conditions), dielectric properties, geometry, response tags, $`H`$ calibration, environmental conditions |
| State and drive | measured $`u,v,w,p`$, four rates, drive/affinity, $`\Theta,\rho_{\rm ext}`$ or independent equivalent normalization, time since preparation |
| Force | signed force and torque, sensor coordinate, all relevant support/receiver forces, uncertainty, baseline, blind analysis flags |
| RF and instrument controls (where applicable) | measured local waveforms/phase, drive and actual accepted/reflected power, signal pickup, cable/fixture controls, thermal/loss and dummy-load readings |
| Energy and reaction | actual supplied powers, stored-energy changes, heat/flux data, displacement/velocity, pressure, residual reaction and uncertainty |

Keep SI units and sign conventions explicit. Define the statistical model and exclusion criteria in advance; report absolute errors, confidence or credible intervals with assumptions, and correlations among measurements. For nulls, use a declared equivalence margin tied to instrumental resolution and the frozen contrasting prediction, rather than interpreting a nonsignificant test as proof of zero. Report failed validity checks and data insufficient to test a claim.

### Minimum evidence ledger

| Unproven concept | Primary validation route | Specific failure that matters |
|---|---|---|
| Actual carrier and material tensor | Stage 1–2 | No independently measurable carrier or wrong constitutive response in declared domain |
| Effective cubic gap | T1 | Incorrect frozen gap response within the calibrated leading-response regime |
| Driven populations and energy | T2 | Wrong independently measured affinity, gate, relaxation or dissipation |
| Interior charge sensitivity | T3 | Null or wrong predicted signed response with verified profile and adequate resolution |
| Fixed two-face voltage curve | T4 | Incorrect symmetry origin or scoped curvature |
| Retained charge and polarity | T5 | Failure of scoped difference/decay rule or sustained stationary response with only drive removed |
| Material axes/range/ratios | T6 | Wrong frozen angle/spacing/sign or symmetry null |
| Frequency mechanism | T7 | Wrong scoped phase null or dynamic prediction |
| Conventional thermal channel | T8 | Fails its scoped same-state bound or depth null after validation of assumptions |
| Absolute force/whole body | Stages 4, 6 | Independent force mismatch, unresolved conventional artifact, or missing energy/momentum closure |

Until those tests are completed, PT3.51 remains a conditional mathematical research proposal. The manuscript and reproducibility package deliberately contain no experimentally measured anomalous-force dataset.
