# Independent validation manual

## What would constitute success?

The hypothesis has three distinct levels. A mathematical demonstration verifies equations, not a physical mechanism. A conventional laboratory analogue may verify the statistical-force structure but not establish the proposed electrically controlled carrier. Only a controlled experiment that measures the material coupling, driven medium, force magnitude and reaction independently can validate an implementation of PT3.51. Failure of a specified branch under its stated premises is informative; endlessly changing the unmeasured coupling after observing force is not.

The suggested physical experiments below are **research protocols for appropriately equipped, qualified laboratories**, not construction instructions. Work with charged dielectrics, vacuum equipment, optical sources, radio-frequency equipment and stored electrical energy requires institutionally approved equipment, risk assessment, procedures and trained operators. The synthetic charge patterns are mathematical targets, not instructions for injecting charge or selecting a voltage. Use the simulation program if the necessary lab and safety controls are unavailable. No required physical apparatus has yet been established.

## Stage 0 — Reproduce the mathematics

1. Clone the repository or download its source. Install Python 3.10 or newer. No third-party packages are required.
2. From the repository root, run:

       python reproduce.py

3. Confirm the final PASS line and check the automatically written [verification report](../results/verification.json). Verify the stated matched total charge, field energy and endpoint fields independently by summation.
4. Double the number of spatial intervals and increase the integration margin in a local copy. Check that normalized forces converge and that symmetry nulls tend to numerical roundoff. Compare with an independent quadrature of $-\oint p\,dw$ and, by integration by parts, $+\oint w\,dp$.
5. For the rotor, calculate the orientation average directly over the sphere using an independent quadrature and compare to the series. For the quantum branch, construct spin matrices separately and calculate the trace and spectrum.
6. Verify the three-reading inequality for independently selected positive coefficients only when all its premises hold. Test counterexamples with moving charge profiles or a changed gate to demonstrate the scope, not to tune the model.

**Expected checks:** the A/B mirror has opposite force, C has zero at zero bias, drive-off and equal-tag controls are numerical nulls, the fifth-order correction reduces the weak-field error in the defined example, and the spin-3/2 operator obeys $K^2=3uI$. Failure of a numerical assertion requires debugging or revising the mathematics before moving to experimental claims.

## Stage 1 — Identify and characterize a real physical interaction

Before any proposed force test, identify a **candidate carrier** and a concrete material-sensitive response operator. This is the major unresolved prerequisite; neither the theory nor any of its charts identifies such a carrier. The exploratory search is mechanism-neutral and unrestricted by classical physics; quantum, relativistic, nonclassical, emergent and presently unknown frameworks may be investigated. The following checklist concerns verification of a sufficiently developed candidate, not entry conditions for the exploratory search. No illustrative microscopic branch is mandatory. Ordinary forces are controls, not constraints on candidate identity or fundamental dynamics. Where a candidate requires a different effective model, document it as a separate variant with its own quantitative verification and falsification criteria.

1. State what the carrier is, the relevant physical degrees of freedom, microscopic interaction Hamiltonian, governing equation or other explicitly defined dynamical framework (when available), and its predicted spatial range, symmetries and propagation behavior. A known externally supported driven medium can be an analogue; do not relabel it as a new field.
2. Identify observable states plus and minus, how they are prepared and detected, their conditional mixing time, and means of separately varying two invariant controls. Establish a calibrated map from a real tensor observable to the hypothesis's dimensionless $H$; measuring an ordinary dielectric constant alone does not establish that map.
3. Establish the coupling of ordinary polarization and/or measured trapped charge to $H$. Define $E_*$ before the experiment; its numerical convention can be arbitrary but cannot be adjusted after observing force. Estimate $A_0,\chi_i,\ell$ from independent spectroscopy, spatial correlation, response measurements and geometry. Check whether the exponential kernel and quadratic tag law fit within measurement uncertainty. If a different constitutive law is required, label and freeze a new variant.
4. Identify external reservoir density or equivalent spectral normalization, energy scale $\Theta$, mechanism of maintaining population drive, thermal state, physical momentum sink, and how it responds to source displacement. Demonstrate that the proposed reservoir is not just part of a mechanically co-moving assembly.
5. Bound background forces using ordinary electrostatics, magnetic coupling, radiation momentum, thermal expansion, convection/residual gas, fixture interactions and pressure-dependent effects. Take explicit measurements rather than assuming shielding excludes every mechanism.

**Go/no-go:** if a carrier or its independently calibrated coupling cannot be identified, report the hypothesis as unvalidated. Do not invent numerical material constants, infer an unobserved spectrum from a force alone, or claim an experimental null falsifies all unspecified carriers. Once a concrete implementation is frozen, its predictions can be rejected.

## Stage 2 — Calibrate charge state before measuring force

This stage tests the charge-distribution premise without reference to any claimed force.

1. Select well-characterized dielectric specimens whose reversible polarization, geometry, permittivity, conductivity, and charge storage can be determined independently. Record thickness maps, electrode geometry, temperature, humidity, material lot, and prior preparation. Use one matched fixture and specimen family.
2. With the lab's approved preparation method, produce a range of measurable depth profiles. Measure the signed charge profile $\rho_t(z)$ independently of force; calibrated pulsed electro-acoustic profiling is one established approach when its spatial resolution is adequate [4–6,11]. Use the current appropriate calibration procedure for the instrument; the published IEC technical specification describes a PEA calibration method [11].
3. Determine the effective spatial resolution, decomposition of electrode and internal contributions, baseline, attenuation and uncertainty. Test that the measurement itself does not change the preparation; if destructive, use documented replicate specimens and quantify matched-preparation variability.
4. Measure the dielectric permittivity and both electrode charges separately. Integrate the depth profile to calculate $S,M$ and stored field energy under the ideal planar model. Solve the actual multidimensional electrostatic boundary-value problem if the approximation is inadequate. Compare reconstructed fields and terminal voltage against independent readings.
5. Identify matched A/B/C candidate states with equal total charge, first moment, energy and boundary readings within predetermined uncertainty bands. The analytic five-interval construction is a **target symmetry**, not a requirement to manufacture exactly four charge sheets.
6. Verify preparation at each bias and characterize its time dependence. Distinguish a floating isolated state from a verified zero-voltage clamp. Do not assume that removal of supply means zero electric field inside the dielectric.

**Falsifiable premise:** for a specific calibrated implementation, if the material response is not consistent with the proposed even-in-local-field tag and structural tensor within declared uncertainty, reject that constitutive branch. If comparable charge states cannot be realized or independently measured at the required resolution, the matched-profile force test is inconclusive, not positive or negative evidence of the interaction.

## Stage 3 — Measure the population Hamiltonian and driven kinetics

### T1. Cubic and fifth-order classical rotor fingerprint

1. Choose a directly measurable candidate for the orientation and two oppositely coupled sectors. Verify the conditional equilibrium approximation by measuring their intrasection relaxation separately from inter-sector mixing.
2. Independently vary the eigenvalues of the calibrated $H$ while maintaining realizable traceless spectra; sample both signs of $v$ and at least several independent $u$ values. Include matched spectra $(-h,0,h)$ and a common rotation control.
3. With the drive off, measure equilibrium populations across the two sectors or measure their free-energy difference by a calibrated spectroscopic method. Obtain $w=\log[p/(1-p)]$ at equilibrium after subtracting any independently measured field-independent sector offset. A level splitting alone must be appropriately thermally averaged before it is equated with $w$.
4. Fit the weak-limit slope $G_0=w/v$ only to these population data. Freeze it and compute $\lambda=(105G_0/8)^{1/3}$ using its signed real cube root. Predict the fifth-order coefficient and the independent alignment $C=2\lambda/15$; do not fit them separately to force.
5. Hold out higher-amplitude, weak-field data within the series range and a set of matched-u/opposite-v contrasts. Compare the measured slope of $\ln|w/v|$ against the prediction $-4\lambda^2/55$. Also compare the exact orientational partition at finite amplitude, calculated independently from sphere quadrature.

**Expected:** planar-spectrum null, odd response under genuine $H\to-H$, common-rotation invariance in isotropic surroundings, linked cubic/fifth-order coefficient. A reproducible departure outside uncertainty rejects this rotor model if its thermal and symmetry assumptions were verified. If the material has another splitting or anisotropy, specify and separately test a modified model rather than retroactively relaxing the original.

### T2. Quantum rank-two fingerprint (alternative to T1)

1. Independently identify spin-$j$ sectors and calibrate the complete Hamiltonian, including unwanted fields, baseline splittings, possible mixed manifolds and temperature. Verify the rank-two operator $H_{kl}\{J_k,J_l\}/2$ and equal-opposite couplings using spectroscopy.
2. Select independently realizable positive- and negative-$v$ tensors at matched $u$. Measure the thermal sector log odds under drive-off conditions. Control or subtract measured baseline energy differences without fitting force.
3. For each independently characterized spin, compare the extracted cubic coefficient to $G_j$. For pure spin 3/2, independently check the predicted two doublets and $K^2=3uI$; matched sectors must give zero $w$.
4. If strengths differ, measure both $\lambda_\pm$ separately. Form the odd log-odds contrast at actual $H$ and $-H$, holding temperature and all other parameters fixed; compare to the cubic coefficient calculated from those strengths.
5. Establish whether there are actual closed driven transitions between those sectors. Separate spectral lines or different decay rates of unrelated states do not establish a driven two-channel population.

**Expected:** the specified matched spin-zero and spin-half rank-two operators vanish, spin one has the declared negative cubic coefficient, spin 3/2 has the exact null, higher spins have the calculated coefficients. Other splittings can break the restricted predictions; their presence means the ideal branch is not the appropriate physical implementation, not that the null is disproved universally.

### T3. Rate gate, drive, and relaxation

1. Use the independently identified channels to prepare and monitor the two-state population at several calibrated $u,v$ values. Estimate channel-resolved forward/backward rates with an appropriate time-resolved measure; merely fitting a total relaxation time does not identify four rates.
2. Establish stationary rates separately for each drive configuration, including sign reversal and removal. Fit $k_0,\beta,\delta$ using the **rate data only**. Compare the independent rate ratios to $w+2a\delta$, and the summed log odds to $w+b(u)$.
3. Measure transient relaxation after small changes; compare with predicted $\tau_p$ under fixed conditions. Check stationarity and drive-off equilibrium, repeated after sufficient relaxation.
4. Calculate signed cycle current $J_+$ and the affinity from measured rates, then compare to independently measured energy supplied and dissipated. Where common thermal local detailed balance is applicable, verify its positive dissipation requirement.
5. Make a holdout list of rate configurations, predicting occupations, relaxation and drive-off nulls before acquiring that list.

**Expected:** independently measured stationary occupation and affine ratios agree; positive-rate dynamics relax to their stationary state, and no equilibrium circulation survives. If no such driven cycle is measured, the physical two-channel realization is not supported. A force alone cannot identify the rate law.

## Stage 4 — Freeze a force prediction in SI units

Using the Stage 1–3 independent data, publish a timestamped prediction table for the geometries below **before** measuring the corresponding forces. State the exact theory branch, including $w$, measured $H(z)$, $p(z)$, density normalization, active area, energy scale, and response length. Decide whether the stationary approximation is physically justified (compare intrasection relaxation, $\tau_p$, external transport, preparation drift, and source-motion times). If it is not, solve a separately specified dynamic model or postpone the comparison.

Propagate uncertainty from the depth inversion, fitted population/rate parameters, temperature, active geometry, and the independently established pressure scale. An independent prediction in newtons is

$$F_{\rm pred}=-\rho_{\rm ext}\Theta A\oint p\,dw.$$

The absolute scale must not be obtained by forcing this equation to reproduce the force data. The normalized response and the absolute normalization should be tested separately. If the scale cannot be independently measured, label the test sign/null-only and do not claim magnitude prediction. Preregister a reasonable uncertainty model, including calibration correlations. Do not change signs, geometry, model branch or unknown parameters after unblinding.

## Stage 5 — Force tests and apparatus controls

### General protocol for each test

1. Define the complete system boundary: device, electrodes, supply if co-mounted, fixture, enclosure, independently supported reservoir, and instrumentation. Determine what the force sensor actually measures and establish how internal stresses are excluded from a net body-force claim.
2. Calibrate the signed force and torque sensors with traceable known disturbances over the relevant band, including drift and cross-axis response. With the equipment in its final configuration, measure an inactive specimen, matched dummy, and known conventional force control. Track fixture and shield forces, residual gas/pressure where relevant, magnetic field, vibration, temperature, moisture, leakage and all energy supplies.
3. Prepare specimen conditions and verify the charge profile and candidate-state measurements. Randomize measurement order using concealed labels independent of the force analyst. Include repeated independent preparations and, where feasible, distinct instruments or laboratories. Define repeat count and detectable contrast from a pilot noise/calibration study, not a fixed sample count chosen after inspection.
4. Measure signed force after population equilibration and while the charge state is stable. Log time-resolved raw readings, calibration and all covariates. Keep data from failed or null trials and describe exclusions based on preregistered instrument/status criteria, not force sign.
5. Unblind only after signal processing, baseline, filter settings, model prediction, uncertainty and exclusion rules are frozen. Compare each predicted contrast with the signed measurement and report estimates with intervals and residuals.
6. Repeat with physical inversion and with the external receiver/support monitored independently. Change external boundary conditions in controlled ways and compare to conventional force calculations. A difference that vanishes under controlled isolation of a fixture may identify an apparatus effect rather than a new interaction.

### T4. Matched interior order at fixed boundary readings

Use the verified A/B/C preparations from Stage 2, randomized within the same geometry. At clamped zero applied bias the model predicts A and B of opposite sign and C zero. If the bath drift is negligible, measure both applied bias signs as well. At a matched $|x|$, form

$$\mathcal C(x)=\frac{F_A(x)+F_A(-x)-F_B(x)-F_B(-x)}4.$$

At zero this is half the signed A-minus-B difference. The contrast cancels a common offset and an identical two-face response. It does not cancel all environmental differences; verify matching external stresses and profile measurement. The preparation labels must stay hidden from the analyst until calibration is frozen.

**Decision:** a resolved predicted contrast is an interior-order signal, not by itself evidence of new-field coupling. A result consistent with zero with uncertainty substantially smaller than a frozen nonzero prediction rejects the specific implementation in that regime. A sign contrary to the frozen prediction rejects its signed response, subject to validated convention and controls. Failure to match fields, profiles, or direction is inconclusive.

### T5. Bias curvature and the two-face symmetry point

With verified unchanged charge profile and equal response sites, schedule a randomized grid around the independently derived $x=-M$. The full stationary two-face model is odd around this center; record the sign zero within the combined uncertainty on $M$ and bias. In the weak-amplitude regime compare the local slope and negative curvature branch with the analytical polynomial and full integral. Use repeated matched preparations to test profile stability instead of equating slow-sweep history with fixed state.

**Decision:** reject the fixed two-face variant if a stable profile gives the wrong symmetry point or curvature beyond uncertainty in the valid regime. A systematic need for interior sites is a reason to test the separately specified full spatial model, not to change the fixed variant after unblinding.

### T6. Retention and rapid polarity change

Use the same preparation and validated state readout. In one defined condition with maintained external drive, collect $F_+,F_0,F_-$ at matched applied biases and a verified clamp, allowing sufficient population settling without meaningful charge redistribution. Use reversed randomized sequences on independently matched preparations to estimate history bias. Apply the difference inequality only in the declared two-face rising regime. Separately track the profile and predicted force as a function of time at clamped zero bias; compare decay to measured $\tau_q$ when common exponential charge decay holds.

Perform equivalent measurements with a genuinely disconnected/floating supply and, independently, with the actual external state drive removed. Monitor terminal voltage, charge, rates, and state relaxation in every case. The hypothesis predicts a stationary null after the only external drive is removed, even if charge survives. It allows force retention only when the relevant nonzero drive and asymmetric electrical state persist. Fix the time-window criterion before measurements.

**Decision:** sustained force after verified equilibration with $\delta=0$ conflicts with this driven mechanism; look for background forces or a different independently evidenced drive. A mismatched decay alone may indicate nonuniform trap kinetics; apply the predicted exponential only after verifying its premises.

### T7. Layer-axis angle, spacing, and charge ratio

Construct independently verified conditions with anisotropic response sites and different calibrated tags. Measure each material's axis and charge state separately; changes of mechanical geometry are not allowed to masquerade as rotation of the material tensor alone.

1. Vary the relative axis angle while holding tags and other geometry fixed. Include the predicted sign-transition regions from the independently computed curve, common rotation, reversing relative-angle sign, and a 180° flip of one axis. Repeat with exchanged tags and with identical tags.
2. Vary overlap/spacing independently; measure $\ell$ using non-force data. Compute the signed curve from the same frozen kernel rather than assuming force grows with proximity or number of layers.
3. Where two cells are independently addressable and have a common verified linear relation between charge and field, vary the charge ratio at fixed total electric-field energy. Include equal charge as a null. Compare to the full integrals and the weak-response ratio limit; measure energy expenditure instead of treating ratios as efficiency.
4. Compare aligned stacks and different spacings to separate additive independent responses from cross-cell interactions. Control external supports and dielectric/fringing fields; simple layer-count scaling does not identify an external interaction.

**Decision:** a valid physical mapping that fails the signed angle curve or symmetry controls rejects that calibrated branch. A measured direction change induced only by altered fixture or charging is not a material-axis test. A favorable relative ratio is not a prediction of absolute force or improved efficiency.

### T8. Finite-frequency and phase null

1. Use measured local fields and state rates, not just source voltage or nominal phase. First establish two symmetric identical sites with equal tag amplitudes and offsets, quasistatic relative to relaxation, otherwise matched preparation and fixed drive.
2. Test a frozen set of phase lags; compare cycle-averaged signed response to the predicted all-phase null and characterize all frequency-dependent ordinary forces and pickup.
3. Independently vary amplitude asymmetry, DC offset and frequency. For nonquasistatic cases integrate the measured master equation with specified phase and independently tested population dynamics. Record the actual drive dissipation, power, reaction, harmonic content, and matched mean/RMS electrical preparations.
4. Remove the measured RF drive or gate separately from stored charge if they are experimentally separable, then observe relaxation.

**Decision:** equal-amplitude quasistatic phase-induced mean force after verified symmetry and conventional control subtraction directly conflicts with the scoped null. A nonzero response in an asymmetric or finite-rate system is not automatically predicted; it requires a frozen dynamic calculation and independent source/reaction.

### T9. Distinguish a conventional thermal near-field channel

For a specifically identified passive, linear, near-equilibrium two-body nonreciprocal thermal channel, measure $\gamma,\kappa_T$ and $a_T$ in the same geometry, state, temperature, and calibrated response definitions. Reverse the relevant in-plane bias and temperature difference with fixed mean temperature according to the actual system's symmetries. Compare the odd-odd stationary contrast to the same-kernel bound $Ta_T^2\le\gamma\kappa_T$. Scalar heat flow and far-field optical contrast measured on another device do not supply this signed response.

If testing the ideal depth filter from the mathematical appendix, use matched weak perturbations on identical layers and separately vary receiver gap by $2h$. Form the four signed N/D contrasts under comparable conditions and check the broadband null. First measure any changes in spectra, attenuation, multiple scattering, and ordinary boundary forces. Failure under its verified premises rejects that ideal filter, not all thermal force mechanisms.

This is a comparator, not a substitute for T1–T8 or proof of the PT field. For an actual electromagnetic channel, close reaction and supplied heat with the separately supported counterpart and the environment.

## Stage 6 — Whole-system momentum and energy closure

Even a convincing interior-order force contrast is insufficient to establish physical propulsion or a novel field. A complete accounting is required.

1. Identify the direction and location of the reaction predicted by the real candidate carrier. Extend independent sensors to receiver, shielding, frame and supports as appropriate. Monitor emitted radiation and other momentum-flux channels and estimate change in field momentum using the candidate's stress tensor.
2. Test a stationary condition and, where safe and suitable, an independently controlled displacement/velocity regime with measured force. A static force is not a work or power measurement.
3. Compare integrated device momentum change to equal and opposite receiver/field momentum change plus measured boundary flux and external support forces. Compute uncertainty of the full residual, including sensor calibration correlations.
4. Measure electrical, thermal, optical, and other source energies, stored-energy changes, heat losses and mechanical work. Test source depletion/replenishment and candidate carrier stability. Evaluate whether the claimed pressure and interaction can be sustained under independently measured bounds.
5. Repeat in a genuinely independent setup with the same frozen parameters or clearly declared independently measured geometry changes.

**Acceptance:** the particular physical realization must pass its predeclared state/operator tests; signed, null and absolute-force predictions on conditions not fitted to force; conventional-force controls; and momentum/energy balances consistent with conservation. If no external reaction is established or the measurement uncertainty cannot distinguish expected force from ordinary artifacts, keep the result provisional. Never call a missing reaction proof of a new field.

## Data record and analysis checklist

Use one row per force sample or synchronized sample group. Keep larger raw profile, spectroscopy and calibration records by immutable file identifiers. An empty template is included in [results/measurement-template.csv](../results/measurement-template.csv). At minimum record:

| Group | Required fields |
|---|---|
| Provenance | run and blinded specimen ID, UTC time, operator, independent preparation ID, calibration IDs, version/hash of frozen prediction |
| Electrical | signed terminal voltage and current, electrode charges, depth-profile reference, $S,M,x$, $E_*$, clamp/floating state, stored-energy estimate and uncertainty |
| Material | layer positions/angles, dielectric properties, geometry, response tags, $H$ calibration, environmental conditions |
| State and drive | measured $u,v,w,p$, four rates, drive/affinity, $\Theta,\rho_{\rm ext}$ or independent equivalent normalization, time since preparation |
| Force | signed force and torque, sensor coordinate, all relevant support/receiver forces, uncertainty, baseline, blind analysis flags |
| Energy and reaction | actual supplied powers, stored-energy changes, heat/flux data, displacement/velocity, pressure, residual reaction and uncertainty |

Keep SI units and sign conventions explicit. Define the statistical model and exclusion criteria in advance; report absolute errors, confidence or credible intervals with assumptions, and correlations among measurements. For nulls, use a declared equivalence margin tied to instrumental resolution and the frozen contrasting prediction, rather than interpreting a nonsignificant test as proof of zero. Report failed validity checks and data insufficient to test a claim.

### Minimum evidence ledger

| Unproven concept | Primary validation route | Specific failure that matters |
|---|---|---|
| Actual carrier and material tensor | Stage 1–2 | No independently measurable carrier or wrong constitutive response in declared domain |
| Classical cubic/fifth-order connection | T1 | Incorrect coefficient link or planar null under verified matched isotropic coupling |
| Quantum counterpart | T2 | Incorrect calibrated rank-two selection rule under stated premises |
| Driven populations and energy | T3 | Wrong independently measured affinity, gate, relaxation or dissipation |
| Interior charge sensitivity | T4 | Null or wrong predicted signed response with verified profile and adequate resolution |
| Fixed two-face voltage curve | T5 | Incorrect symmetry origin or scoped curvature |
| Retained charge and polarity | T6 | Failure of scoped difference/decay rule or sustained stationary response with only drive removed |
| Material axes/range/ratios | T7 | Wrong frozen angle/spacing/sign or symmetry null |
| Frequency mechanism | T8 | Wrong scoped phase null or dynamic prediction |
| Conventional thermal channel | T9 | Fails its scoped same-state bound or depth null after validation of assumptions |
| Absolute force/whole body | Stages 4, 6 | Independent force mismatch, unresolved conventional artifact, or missing energy/momentum closure |

Until those tests are completed, PT3.51 remains a conditional mathematical research proposal. The manuscript and reproducibility package deliberately contain no experimentally measured anomalous-force dataset.
