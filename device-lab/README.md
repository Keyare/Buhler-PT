# Paddle · Device lab

**[Open the designer](https://keyare.github.io/Buhler-PT/?v=3.1)** · [Equations, LaTeX and Python](https://keyare.github.io/Buhler-PT/?v=3.1#equations) · [Standalone HTML](index.html)

Paddle is a 3D sandbox for the DM-CONVERGE hypothesis. Change an electrode shape, adjust the distance between faces and compare modeled thrust. No particle supply, sustained net force or working propulsion device has been established. The numbers describe conditional model behavior and provide no basis for choosing safe operating voltages.

## First design

The T-blade preset uses nine parallel ribs on a common backing, facing one return electrode. The reference dimensions follow the multi-blade example in [US11511891B2, Figs. 21–22](https://patents.google.com/patent/US11511891B2/en). The assumed 6.35 mm pitch, 0.635 mm electrode thickness and material model are illustrative. One stack layer is one complete pair. The default uses the 1054689 profile at 10²⁰ m⁻³ and an illustrative pair of opposing beams at 220 km/s with zero terminal delay. The density is independent of earlier fits.

1. Pick **T-blade**, **Flat plates**, **Cone** or **Curve**. Drag the model to orbit. **Spread** exaggerates separation visually and leaves all physical dimensions unchanged.
2. Add a layer. In **Layout**, pick even, alternating, tapered or individual spacing. One editor covers the gap inside each pair and the link to the next pair. Select an interval to locate it in the drawing. Choose **Dimensions CSV** for numerical values.
3. In **Stacking**, compare a shared stream that is depleted by earlier encounters with a fresh supply at every active gap. Flipping alternate pairs removes the voltage across a link when the adjacent drives match. The signed charge-overlap score can increase, reverse or cancel as spacing changes. It is dimensionless. The separate driven-bath estimate must never be added to the modeled thrust.
4. **Optimize gaps** samples uniform, alternating and tapered layouts and refines individual gaps under the current size and field constraints. It holds the shape, layer count, voltage, population and wiring fixed. Choose a forward, magnitude or collective objective. The best sampled result has no global optimality guarantee.
5. Select **Equations** and tap a name for a short explanation. **Open equation and downloads** gives the full mathematical expression, symbol definitions, a LaTeX document and a Python example. The examples use the standard library or NumPy as indicated by the imports. They can run independently. The catalog includes alternative hypotheses and checks beyond the active calculation.

The blade calculation clips the projected contacts to the return and evaluates tip and valley fields separately. The cylindrical model integrates the radial field and normal projection. Cones use a local curved-field approximation with 48 axial strips and finite overlap. These are geometry-dependent approximations. Fringing fields, the external source and full 3D momentum balance remain unresolved. The 255 mm envelope and weak-field checks gate the displayed force.

**Decay width** describes the range of energies over which a state responds. The induced rate at fixed coupling peaks at ℏ(γᵦ−γₘ)/(2Δ) = 1. For a fixed particle, changing the spacing adjusts the field and residence time. A conversion rate times crossing time near one makes the conversion probability especially sensitive to changes. It need not maximize net thrust. The gap optimizer uses the selected pressure or collective objective.

## Change particles and charge in Designer

**Particles** changes the live thrust. **Add particle** creates a mixture. Relative parts of 3 and 1 assign 75% and 25% of one total density. In Auto, a mix drawn entirely from the three featured candidates uses the first-conversion calculation. Other mixes use a common pressure model for all members and can give tied estimates. The active calculation appears beside the thrust. **Pressure only** reproduces the earlier model, including for saved 3.0 designs. You can switch an imported design to Auto.

At the default 25 kV T-blade settings the first-conversion calculation gives 46.392 pN for 1054689, 19.450 pN for 1055689 and 72.561 pN for 1088491. These are modeled forces at equal assumed density. Ranking changes with the inputs. The [stack equation](https://keyare.github.io/Buhler-PT/?v=3.1#equations/stack-events) includes a runnable example.

Each strip uses the local peak field as the high zone in the two-zone gap approximation and the physical separation as its transit length. The shared supply tracks the surviving fraction for each particle and projected strip. It treats transmitted particles as equal opposing beams again at the next gap. It omits repeated scattering. A fresh supply replaces the entire population at each interval. The choice of response direction is independent of electrical polarity. These are unverified transport assumptions.

**Charge** controls first polarity, pair orientation, relative permittivity and each layer’s percentage of the main voltage. Add a layer and enter one relative charge magnitude per layer under **Charge ratios**. **Apply ratio** adjusts drive fractions for the current capacitances. It sets the highest required fraction to 100%. Later changes to spacing keep the voltages fixed, so check the actual ratio after optimizing. Within each ideal gap the two faces have equal and opposite free charges. The [charge equation](https://keyare.github.io/Buhler-PT/?v=3.1#equations/drive-ratios) explains the difference between layer charge and the charge across a link. Changing permittivity alone changes charge at fixed voltage. No extra thrust from that change is assumed.

## Explore the current design

- **Plate study** reports face potentials, fields, signed free and bound charges, and modeled thrust for each pair and link.
- **Reverse** starts at the current thrust. It searches for the density, voltage or common gap scale that could match a selected target, changing one at a time. It checks proposals with the forward model. A sampled search can miss solutions.
- **Sweep** varies layer count from 1 to 48, voltage or all gaps together. Added layers repeat the final drive fraction. Individual spacing repeats the last available gap of each kind. Tapered and alternating presets regenerate for the requested count.
- **Readings** calculates a voltage series and lets you try a specific voltage. These are predictions. The original synthetic examples are separate.

Reviewing a result leaves the design intact until you choose **Use**. Export and load preserve drive settings, population, geometry and response mode. Optional advanced plate tools keep an independent geometry for the original shared-electrode and series studies.

## Test the three candidates

| Profile | ID | Modeled mass in electron masses | Radius (pm) |
|---|---:|---:|---:|
| Dark hydroxyl · 1151.20 GHz | 1088491 | 6.2461 | 14.497 |
| Dark hydroxyl · 106.88 GHz | 1054689 | 4.0000 | 9.284 |
| Dark hydroxyl · 855.30 GHz | 1055689 | 4.0000 | 14.497 |

All three have an OH-like pair of opposite-parity levels and use metastable hydrogen as the quenching analogy. The frequency label is the modeled splitting Δ/h. It does not imply a detectable spectral line, a chemical formula, or a specific number of constituent electrons. The two lighter profiles also have a mass comparable to dipositronium.

1. Open **Compare**. The default rotor comparison uses the same illustrative number density of 10²⁴ m⁻³ for each particle by itself. Select **Fitted at 220 km/s** to reproduce the original comparison with separate inferred densities. **Fitted at 77 K** transfers densities from the thermal calculation. These choices change density only. The rotor velocity distribution stays fixed.
2. Choose one candidate to inspect all six settings, change the area, or enter a signed target to calculate the required number density. The initial 237 µN target changes only the inverse calculation. The two fitted density presets independently inherit this historical target, so their forward values are conditional.
3. Switch to **Gap test** to vary voltage, face spacing, normal velocity law and terminal delay. Choose **Mix by relative parts** to divide one total incoming population. The three cards show pure populations. The table gives the weighted force and energy contributions. An out-of-domain positive-weight member invalidates the mixture.
4. **Use particle in Designer** or **Use mix in Designer** sets the designer population and total density and selects Auto. A beam-based gap test also copies speed and delay. Geometry stays fixed. To test a gap in the other direction, select an interval in **Designer**, then choose **Test selected gap**. The gap receives its local voltage, separation and projected inner-face area. A T-blade within-pair test uses the tip overlap only. A design consisting entirely of the three supported candidates also transfers its mix and density. **Copy selected gap** in Particles keeps the test population. These copies are snapshots.
5. **Export** saves the scenario, including the full spacing layout and candidate controls. **Load** opens earlier Paddle designs with the pressure response. Legacy plate scenarios open in the advanced workspace. **Export comparison** downloads the current comparison as CSV.

The projected area of a curved face equals its arc width times its length times sinc(θ/2). Gap test uses a one-dimensional, high-field-first coordinate convention. It ignores the pressure model’s efficiency, flight distance, geographic factors and polarity mask. Its single-gap output cannot be multiplied by the number of layers without tracking particle depletion, geometry and replenishment. In the advanced workspace use **Optimize pressure** for the original stack objective. It does not optimize the rotor or first-event calculation.

## Corrected rotor comparison

The three featured IDs lead the original eleven on **largest positive force** in a six-point grid per candidate. Each uses its own previously inferred density, transferred from a 220 km/s calibration. The new normal velocity dispersion is 797.015 m/s. This is a sensitivity test. A different density assumption can change the ranking.

| ID | Peak field (MV/m) | Region width (nm) | Transferred density (m⁻³) | Signed force (µN) | At equal 10²⁴ m⁻³ (µN) |
|---|---:|---:|---:|---:|---:|
| 1055689 | 25 | 581.006 | 3.1300 × 10²⁶ | +373.348 | +1.193 |
| 1054689 | 9.5 | 581.006 | 1.5762 × 10²⁶ | +337.670 | +2.142 |
| 1088491 | 25 | 372.076 | 8.4044 × 10²⁵ | +313.454 | +3.730 |

Both force columns use 8 in² of active area and each candidate's best positive profile. At 25 MV/m and 581.006 nm, 1054689 instead gives −2667.768 µN at the transferred density. The sign records the modeled direction. Adding separate maxima would combine incompatible profiles.

### Force and inverse

Two regions have an attractive sine-squared potential envelope, with the second one quarter as deep. Each region and the empty space between them have width $L\hbar/(m\sigma)$, where $L$ is 1, 4 or 16. This scale describes localized field structure, separate from macroscopic plate spacing. The first field is either 9.5 or 25 MV/m. The speed scale is $\sigma=\sqrt{k_B(77\ {\rm K})/m_H}$. The assumed internal populations are $p=(3/4,1/4,0)$.

For speed $x=|v_z|/\sigma$, the difference $D_j$ between left and right reflection probabilities for incident label $j$ includes all three outgoing labels. The browser uses precomputed dimensionless integrals for the 18 profiles and evaluates the signed force and its inverse for the selected area $A$ and number density $n$.

$$
\kappa=\sqrt{2/\pi}\int_0^\infty x^2 e^{-x^2/2}\sum_j p_j D_j(x)\,dx
$$

$$
F=n A m\sigma^2\kappa,\qquad
n_{\mathrm{required}}=\frac{F_{\mathrm{target}}}{A m\sigma^2\kappa}
$$

A negative inferred density means that the requested direction cannot be reached by adjusting density. The browser performs no interpolation between field or width choices.

### Scattering and source assumptions

In units of $m\sigma^2/2$, each region has a matrix potential $-q u(s I+P)\sin^2(\pi z/L)$ with local dimensionless coordinate $z$, depth ratio $q=1$ or $1/4$, $u=(2/3)(dE)^2/(\Delta m\sigma^2/2)$, and compulsory attractive scalar $s=6.18396226415$. The projectors select $(1,0,0)$ and $(1/2,\sqrt{3}/2,0)$. The six-port amplitudes include multiple reflections between the two regions. Tabulation used 256 midpoint slices per region and 48-point Gauss–Legendre integration per speed interval up to $x=12$.

The Earth-bound fermion check uses $n_P=\pi v_{\mathrm{esc}}^2\sqrt{2\pi}\sigma(m/h)^3/(3/4)$ with $v_{\mathrm{esc}}=11186$ m/s. Its positive force ceiling uses $\max(0,\kappa)$. The separate stationary ideal Bose bound uses the thermal wavelength $\lambda=h/(\sqrt{2\pi}m\sigma)$ and the positive part of the reflection contrast.

$$
|F_B|\leq\frac{A m\sigma^2}{\lambda^3}\sqrt{2/\pi}\int_0^\infty x^2[-\ln(1-e^{-x^2/2})]\sum_j\max(0,D_j(x))\,dx
$$

These checks concern specific hypothetical populations. The required internal levels, preparation, particle supply and physical field profiles remain unverified. A rotor calculation and a quench calculation are alternative hypotheses for a population. Their forces should be kept separate.


### Source sensitivity for 1054689

For this profile at 9.5 MV/m, width multiplier 16, and area 5161.28 mm², the Maxwell calculation needs 1.106315 × 10²⁶ m⁻³ for +237 µN. Two alternative incident distributions keep the interaction fixed. An isotropic shell at 442.54 m/s uses κ = 0.0004458737174 and requires 4.449355 × 10²⁵ m⁻³. Equal, narrow incoherent beams at ±216.765 m/s use κ = 0.002208797995 and require 8.981584 × 10²⁴ m⁻³. Both values use the same reference velocity scale in the force formula. The ideal thermal source bounds apply only to their stated source classes. No sustained preparation or supply is known.

The Maxwell susceptibility check scales the assumed single-particle polarizability with the required density. It gives χ ≈ 1.20305 × n/(1.106315 × 10²⁶ m⁻³). Values of order one flag the need to solve the fields and the population together. The model omits a phase-locked fixed-position example because its force can average away during motion.

### First-event transport (086–088)

An isolated gap of length `g` has two equal zones. The high field proxy is `|V|/g` and the low proxy is half as strong. Their integral is `0.75 |V|`. A measured field map would be needed to convert this profile into a device prediction. Equal populations enter from opposite directions and use the total number density `n`. This construction assumes an external supply of excited particles and free escape of converted products.

For a splitting Δ, dipole μ and rate contrast Γ = γᵦ − γₘ, each zone has

```text
fᵢ = (μ Eᵢ)² / [Δ² + (ℏΓ/2)²]
Uᵢ = Δ fᵢ               λᵢ = Γ fᵢ
vᵢ = √(v² − 2Uᵢ/m)     Qᵢ = 2Uᵢ/(v+vᵢ)
tᵢ = g/(2vᵢ)            aᵢ = λᵢtᵢ
Mᵢ = exp(−aᵢ)           xᵢ = 1 − Mᵢ
```

For immediate conversion, a pair that traverses both zones contributes impulse `I = (Q_H − Q_L)x_H x_L`. When only the low side admits particles the pair contributes `x_L [m(v+v_L) + M_L Q_L]`. Both reflected contributions cancel when neither side admits particles. The single-speed force is `n A v I / 2`. For a common hydrogen-like axial velocity distribution, integrate `n A v I(v) f(v)` from zero to twelve standard deviations, with a normalized full-line Gaussian of width `√(k_B T/m_H)`. The calculation splits at both thresholds and uses 384-point Gauss–Legendre quadrature per nonempty interval. This uses a common velocity distribution across species.

For a retained intermediate with lifetime τ, put `bᵢ = tᵢ/τ`, `Nᵢ = aᵢ [exp(−aᵢ) − exp(−bᵢ)]/(bᵢ−aᵢ)` using its continuous limit at equality, `Gᵢ = xᵢ−Nᵢ` and `Dᵢ = 1−exp(−bᵢ)`. The transmitting pair now contributes `Q_H (G_H x_L − N_L D_H) − Q_L (G_L x_H − N_H D_L)`. A partial reflection contributes `G_L m(v+v_L) + (M_L G_L + N_L D_L)Q_L`. Each trajectory contributes once.

Gross eventual release assumes every first conversion ultimately reaches the ground branch. The in-zone release counts only those reaching it before exit. The local kinetic deficit weights these terminal events by their zone potential. These quantities overlap. None establishes electrical input or absorbed heat.

The model checks point size, weak mixing, intrinsic losses and minimum flight time. Thermal geometry checks use a 220 km/s reference ray. Slow thermal rays, sharp turning points, recapture and a physical source remain unresolved. The original per-species inverse calibrations reproduce 237 µN by construction at 25 kV, 6.35 mm, 5161.28 mm² and 220 km/s. Agreement verifies arithmetic only.

### Verify the calculations

From the repository root, run these checks with Node.js. They extract the functions embedded in the HTML.

```sh
node device-lab/study/rotortest23.cjs
node device-lab/study/eventtest23.cjs
node device-lab/study/tests.cjs
node device-lab/study/shape_test.cjs
node device-lab/study/particle-test.cjs
```

The rotor test checks the 18 signed profiles against stored results and checks inverse densities, area scaling, both source ceilings and ranking. The first-event test exercises immediate and delayed release, the thermal integral, domain guards, and the zero-field limit. The third suite covers the collective calculation. The fourth checks the blade overlap, flat and curved agreement, cone projection, stack order and field limits. The fifth tests first-conversion thrust, shared depletion, mixture sums, unequal drive, signed charge and stored energy. The candidate tests check numerical consistency. They do not test whether the assumed particles exist.

## Advanced study of spacing across 1–48 layers

**[Study, equations and all test results](study/README.md)** · [Summary CSV](study/summary.csv)

Open **Sweep → Advanced plate sweep** to vary within-pair and inter-pair spacing independently or alternate gap sizes on shared plates. Set the grid, voltage, bend, overlap range and charge weighting. **Run 1–48** evaluates the whole grid, keeping the selected particle mix fixed. Switch the ranking between absolute collective response and pressure, inspect signed values and choose **Use** to load a result. The sweep can export every trial including rejected rows.

The collective score C uses the squared bound charge densities and physical positions on the faces of each gap. The optional driven-bath scale and the original flight pressure are separate, uncalibrated trials. Never add them. The pressure optimizer and inverse tool retain the flight calculation.

## Advanced plate workspace

1. In **Plate study → Advanced plate study**, enter 1–48 layers. N layers with shared plates use N + 1 plates. **Separate pairs** uses 2N plates with a spacer between consecutive pairs.
2. Set the length, inner arc width, plate thickness and bend. Choose **Equal gaps** or **Set each gap** to edit the clear dielectric distance for each layer. In **Separate pairs**, use **Set each link** to vary the distances between adjacent pairs.
3. Drag to rotate the 3D view. Tap a gap or the ruler to highlight its exact face positions. Use the arrow buttons to step through every gap, **Detail** to magnify the ruler and edit spacing in the stack controls. Use the front, side or top view for alignment. **Spread** exaggerates thin layers for visibility. Numerical dimensions always use the actual geometry.
4. Open **Exact dimensions** to see and export plate positions, radii, arc lengths, chord widths, clearances and pitches. The CSV preserves the calculated values at browser floating-point precision. These dimensions have no manufacturing tolerances.
5. Select **Edit mix**, choose a family and variant, and add more populations if desired. Relative parts of 3 and 1 represent 75% and 25% of a single total density.
6. Select **Limits** to set the minimum gap, minimum plate thickness and maximum terminal voltage. **Optimize pressure** applies the calculated pressure maximum. **Undo** restores the previous design.

Use **Pin** to compare against a reference design. **Reverse design** samples a common spacing for all gaps and links, angles and layer counts to find compact matches to a target force. Unlike the fixed-count optimizer, this is a sampled search. One force alone cannot determine a unique design, population or location. **Readings → Synthetic examples** opens the independent example data. Scenario export, import and calculations run locally.

## Where are the opposite charges?

Open **Charge** in the 3D view. Red marks a positive electrode face, blue a negative face, and gray an uncharged space. Dashed boundaries mark links between separate layers. Tap a distance under **Charged faces** to edit that interval. **Response** colors the independently assumed direction of momentum transfer.

| Plate layout | Electrical model |
| --- | --- |
| Shared plates, parallel | Adjacent plates connect to opposite terminals. Both sides of each interior electrode carry the same sign. The field direction alternates. |
| Shared plates, series | Each floating plate carries equal and opposite charges on its two faces. The nearest opposing charge may lie across metal. No field is assigned inside that conductor. |
| Separate pairs, same direction | Each pair sees the full terminal voltage. Opposite potentials face across each spacer. The model includes those additional dielectric intervals in the capacitance, field limit and encounter calculation. |
| Separate pairs, alternate direction | Adjacent pairs present equal potentials across their spacer. This idealization assigns zero charge and field to those faces. The spacing still affects stack dimensions and distances to later encounters. |

**Face positions, nearest neighbors and charge** reports each gap-facing surface, its position in millimetres along the normal from the first plate’s inner surface, the nearest opposite face in either direction, and the material path. Equal-distance ties are retained. The nearest physical neighbor can differ from the nearest across a dielectric. Fringing and charge on the backs of the two end plates are excluded.

The ideal free charge is Q = C ΔV for each biased interval. Free surface density is the signed charge divided by that face’s actual area. The adjacent bound dielectric surface carries −(1 − 1/εᵣ) times that density. These are calculated interface charges. The model has no measured distribution of injected or trapped charge inside the material.

## Do even counts win?

The [full sweep](study/README.md) found cancellation for flat, mirror-symmetric profiles. A flat alternating sequence of two unequal gaps can have a nonzero collective response at 24 layers and zero at 23 and 25. This does not establish a unique optimum.

**Compare even and odd counts** evaluates neighboring layer counts including 23, 24 and 25 for your current settings. On **Reset**, those three give approximately 127.02638 µN each because the shared inlet is almost exhausted. The model has no general parity bonus. Alternating contributions can cancel when their magnitudes match. Unequal fields or survival can break that cancellation. A field reversal alone leaves the trial encounter probability unchanged because it depends on the square of the field.

Mathematical response sites, charged surfaces, conductors and active layers are distinct counts. For example, 24 physical layers use 25 shared plates or 48 separate plates. Pair order does not establish an optimum count.

## Pressure model inputs

| Selection | Variants | What the model uses |
| --- | ---: | --- |
| Dark hydrogen · M313256 | 31 | Fixed-coupling hydrogen-like group, including the default |
| Dark hydrogen · G407521 | 32 | A second coupling choice |
| Dark hydrogen · G313313 | 32 | A third coupling choice |
| Dark hydrogen · G754657 | 37 | A group with a 10 to 1 constituent mass ratio |
| Dark hydrogen, dark helium, dark water, dark ammonia, dark hydroxyl and dark methylidyne | 6 | Separate exploratory analog profiles |
| Dark hydroxyl · 1151.20, 106.88 and 855.30 GHz | 3 | Featured doublets with their modeled masses, splittings, lifetimes and weak-field caps |

The first four groups supply hypothetical masses, transition energies, 2P lifetimes and weak-field limits. Different couplings in one mix are a hypothetical coexistence assumption. The six independent analog profiles use **ordinary analog masses and field-free state lifetimes** as substitutes for unknown dark values. The word “dark” labels the hypothesis. It does not identify an observed species.

For the six ordinary analog profiles the lifetime is the reciprocal of the assumed zero-field rate, averaged over the upper magnetic states where applicable. Their 62.0612 MV/m cap is the upper end of an illustrative field comparison, calculated as 25 kV × 16 / [6.35 mm × (1 + 15 × 0.001)]. It has no standing as a physical weak-field or safety limit. Mixed cases take the lowest cap. See the embedded table in [index.html](index.html) for the inputs.

For the three new candidates the pressure trial uses τ = 1/γₘ and a weak-field cap of 0.1 min(√(Δ² + (ℏΓ/2)²), B)/μ, with B equal to half the difference between the terminal drop and the doublet splitting. This is a validity check for the assumed model. It is not an electrical safety rating.

The pressure model uses a common encounter curve for all populations. For very long lifetimes the pressure-survival factors can be nearly identical. Such ties follow from the model assumptions. The calculator does not solve the individual Hamiltonians or the complete scattering, quenching, decay and replenishment cycle.

## Geometry and force

Each layer is a flat slab or concentric sector extruded through length L. The model integrates the normal over the area. Symmetry cancels transverse components, leaving the axial component. It neglects end and edge fields, supports, trapped charge, leads and finite material effects.

With bend θ in radians, first arc width W, gaps gⱼ and plate thickness t, the radial depth is D = Σgⱼ + (M + 1)t. Here M counts all dielectric intervals, including any uncharged spacers. The innermost plate starts at radius Rᵢ = W/θ − t and the outer face ends at Rₒ = Rᵢ + D. The outer span is 2Rₒ sin(θ/2), the height is D + 2Rᵢ sin²(θ/4) and the occupied sector volume is Lθ(Rₒ² − Rᵢ²)/2. At zero curvature the dimensions are W, L and D. All three external dimensions must fit 255 mm.

The thermal calculation weights the incident flux by normal momentum. The pressure scale of a perfectly reflecting face is n₀kT. The field-free survival factor S(d) decreases with distance. Mixtures average S using the selected number fractions. A shared inlet counts each arriving particle once. Independent inlets require a fresh supply for each biased gap, including a biased spacer. The **Equations** tab gives the field, survival, geographic and force formulas.

## Why the plate study optimizer finds its pressure maximum

The optimizer keeps the layer count, particle identities and fractions, total population, temperature, response law, directional efficiency, feed mode, flight policy and site fixed. Changing the supply would change the physical question. Permittivity affects stored energy and capacitance only. The optimization varies dimensions, gaps, plate thickness, curvature, terminal voltage and response orientation. Shared stacks may switch between series and parallel. Separate pairs retain their topology and pair order, so the number of biased intervals stays fixed.

Let B = 255 mm, a be the minimum gap, t₀ the minimum plate thickness, U the voltage ceiling and G the mixture field cap. The optimization ranges are 0.001–1 mm for a, 0.001–20 mm for t₀, and 0–100 kV for U. Manual gap sizes can be larger. If Ma + (M + 1)t₀ exceeds B, no stack fits.

**Solution.** Set W = L = B, θ = 0, every gap to a, every plate to t₀ and the wiring to parallel. Set the field to E₀ = min(G, U/a) and the voltage to aE₀. Align all active responses so the signed projection is positive. Zero supply, zero projected imbalance or zero bias produces zero force. Other layouts may tie.

**Area and field bound.** For a curved gap at radius r, its axial projected width is c = 2r sin(θ/2). A gap receives at most U, so its peak field satisfies E ≤ U/[r ln(1 + a/r)] and E ≤ G. If G limits the flat design, every admissible field is already bounded by E₀. Otherwise, using x = a/r,

```math
\frac{E^2}{E_0^2}\leq\left[\frac{x}{\ln(1+x)}\right]^2\leq 1+x+\frac{x^2}{12}.
```

The last inequality follows by differentiating ln(1+x) − x/√(1+x+x²/12). The derivative is nonnegative because (1+x+x²/12)³ − (1+x)²(1+x/2)² = x⁴(x²+36x+36)/1728. The logarithm and its lower bound both vanish at zero.

For r ≥ 250/3 mm, a²/(12r) ≤ 0.001 mm ≤ t₀, so c times the last bound is at most the outer span. For 0.001 ≤ r ≤ 250/3 mm it is at most 2(r + 1 + 1/(12r)) mm with r expressed in mm. Convexity gives a maximum below 169 mm at the interval endpoints. Hence cE² ≤ BE₀² in the allowed domain. This proof uses the stated optimization floors.

**Independent inlets.** The encounter probability q = 1 − exp[−ln(2) E²/E₅₀²] is increasing and concave in E², with q(0) = 0. Consequently cq(E) ≤ Bq(E₀). The flat layout maximizes both length and survival, and attains the bound for every biased interval.

**Shared inlet.** Let c₀ be the first projected width. Every later projected width is at least c₀. The probability of an encounter through the first k gaps is 1 − exp[−ln(2) ΣEⱼ²/E₅₀²] for active gaps. The same concavity bounds this probability times c₀ by B times the flat value for every prefix. Each path is shortest with the minimum gaps and thickness. Weight the prefix bounds by successive differences of the flat survival factors, taking the final next factor as zero. These weights are nonnegative. Adding gives the total first-encounter bound, attained by the aligned flat stack. No reversed or passive layer can increase it.

## Numerical check

With **Reset** in Design, M313256 at 77 K retains 79.77% of incident pressure after 1 mm of field-free flight. At the default assumed density and 25% directional efficiency, the three-layer example gives 126.97 µN. **Optimize** with the default limits gives approximately 1,377.76 µN for the same mix and supply. Setting zero imbalance gives zero pressure thrust. The separate driven-bath trial assumes its own fixed drive. These numbers illustrate the model. No thrust measurement is implied. The optimum uses idealized 1 µm gaps and plates. Breakdown, tolerances, mechanical feasibility and net lift remain unverified.
