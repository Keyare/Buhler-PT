# Spatial geometry, response-tag contrast and collective overlap

This separate computational supplement explores the conditional PT3.51 model, not a proposed device or calibrated physical thrust. The independent [core theory](theory.md) does not rely on the [public comparison ledger](comparison-data.md). The inventor-reported comparison readings in that ledger are not used to select or normalize the geometry and have not been independently re-extracted or validated here.

![Extended computed layout and resource comparison guide](../figures/pt351-plate-configuration-guide.svg)

## What is collective overlap?

The hypothetical interaction profile of each material response site extends a distance characterized by an unknown length scale. Overlap means that profiles from multiple sites are appreciable in the same spatial region. Their tensors add before their nonlinear invariants are evaluated, so the net response may exceed or fall short of independent sums. Geometry changes the path through those invariants; closeness alone does not guarantee enhancement. No interaction range has been measured.

## Definitions and mathematical calculation

A site is a unit-weight hypothesis for a distinct active response element; **one plate is not established to be one response site**. As in the core model, the hypothetical tensor is

```math
H(z)=A_0\sum_i \nu_i e^{-|z-z_i|/\ell}(D_i+t_i P).
```

We use unit weights, identical transverse axes for the screen, and alternate low and high tags. With the rotation about the longitudinal axis included in sensitivity calculations, let L and H denote the two groups' summed exponential amplitudes, and let the relative transverse material-axis angle be ψ. Then

```math
q=L^2+H^2+2LH\cos(2\psi),\quad y=t_L L+t_H H,
```

```math
u=\frac{q+y^2}{2},\quad v=\frac{y(y^2-3q)}{3\sqrt6}.
```

The stationarity calculation uses w = Gv, a logit gate of 2 atanh(tanh(βu)tanh(δ)), and the longitudinal loop integral

```math
\mathcal F=-\int(p-\tfrac12)\,\frac{dw}{dz}\,dz.
```

The subtraction uses the equal far-end values of w. All computations are dimensionless; conversion to force in newtons requires an independently calibrated density, energy scale and interaction area. The model parameters A0, G, β and δ are illustrative, not fitted; G = β = δ = 1 and A0 = 0.25 for the screen. The reference kernel range is one length unit, not one metre.

## Steps and finite search domain

1. Specify N modeled response sites, initially in alternating L/H order. Two-site units have a within-pair distance s and separation g between consecutive pairs; odd counts end with an unmatched L site. Positions are computed as floor(i/2)(s+g)+(i mod 2)s for zero-based i.
2. Scan counts 2, 3, 7, 8, 9, 11, 12, 13, 23, 24, 25, 47, 48 and 49. Forty-nine is included only as an odd-neighbor sensitivity comparison, not part of the maximum-48 layout recommendation.
3. Scan s/ℓ = 0.10, 0.20, 0.30, 0.45, 0.65, 1.0; g/ℓ = 0.05, 0.15, 0.30, 0.60, 1.20 (not applicable to a single pair); field-magnitude proxy ratios r = 1.5, 3, 8. These are finite sampled domains, not physical operating limits. Tags are proportional to the square of this field proxy under a common coupling coefficient; tag contrast is not a prescribed measured charge or voltage.
4. Compare **fixed per-pair tag proxy**, where t_L + t_H = 0.4 for complete pairs (an unmatched site contributes its own tag), with **fixed total tag proxy**, where all site tags sum to 0.4. These are distinct hypothetical resource conventions, not demonstrated equality of physical energy or power.
5. Integrate the signed force using midpoint quadrature with intervals split at every kernel cusp, maximum step 0.09ℓ and 12ℓ tails. Select the five strongest signed candidates per count/policy, refine at 0.025ℓ with 16ℓ tails, and select the best refined candidate among those five. This is not a global optimum, and the code does not optimize all possible site sequences.
6. Check the selected 2, 8, 12, 24, 48-site cases at half the refined step (0.0125ℓ) and larger tails, together with gate-off, reflection and total-variation bound checks. Compare source amplitude, range, axes, ratio, activity and higher-order gap variants. These are model sensitivity calculations rather than experimental uncertainty estimates.

## Original finite-grid numerical results (revision 3.51.1 preserved)

| Response sites | Per-pair tag proxy (× two-site baseline) | Total tag proxy (× two-site baseline) |
|---:|---:|---:|
| 2 | 1.0 | 1.0 |
| 8 | 168.4 | 46.7 |
| 12 | 333.6 | 60.0 |
| 24 | 495.7 | 43.3 |
| 48 | 517.0 | 22.3 |

These ratios use the small synthetic reference force 0.0000247018. They must not be interpreted as physical improvements, power efficiency, or multiplied by measured thrust. The fixed-per-pair convention permits a larger total tag sum as site count increases, and the fixed-total convention still adds unit structural response weight at every additional site. Neither is a comparison at equal total material, stored electrical energy or drive power. The results demonstrate strong model sensitivity to the chosen geometry and normalization; in this sampled family the 24-site case already achieves about 95.9% of the 48-site normalized force at fixed per-pair tags, while the 12-site case is the largest among these five under fixed total tags.

## How to read the results

The [layout guide](../figures/pt351-plate-configuration-guide.svg) is regenerated by the extended study below; it reports lengths in ℓ units, relative field-magnitude proxy and model force as a **multiple of a stated synthetic two-site reference**. The diagram rescales positions separately for each row to keep the stacks readable; use the printed center-to-center spacings for comparisons between rows. The original table above retains the original finite-grid results and its original reference. Each resource policy uses its own chosen configuration rather than simply rescaling the fixed-per-pair one. The [best-candidate table](../results/geometry-best.csv) includes both configurations and the signed dimensionless force. The [screen](../results/geometry-screen.csv) contains every coarse candidate; the [sensitivity table](../results/geometry-sensitivity.csv) shows changes from the refined reference; the [study record](../results/geometry-study.json) includes assumptions, checks and best candidates.

**How would this model increase thrust?** The model suggests systematically testing the spatial separation, charge-sensitive tag contrast, material orientation and number of calibrated active response sites, not merely stacking more material. Whether the same change increases real thrust is an experiment.

**Odd or even?** There is no general theorem that either wins. The alternating construction leaves an unmatched group for odd N; compare adjacent counts in each resource convention and preserve total absolute electrical preparation in experimental comparisons. The results apply to this family, not every possible stack.

**How high can 48 plates get?** No absolute value follows from PT3.51 without a calibrated site mapping, interaction range, and force normalization. Reported external force values do not establish these parameters. A prior extrapolation to a numerical force in newtons is not supported by this model and has been withdrawn.

**How can gaps and dimensions be assigned?** If an independent range measurement is later available, a nominal normalized interval s can be converted to sℓ. Until then these are mathematical site-center spacings, not a manufacturing drawing or clearance recommendation.

## Extended geometry: distinguish material amount, charge proxy and numerical resolution

The first screen used one unit of structural response weight per site. Holding the raw sum of tags fixed while adding sites does **not** hold the structural contribution fixed; a finer discretization of the same specimen must not create more active material. The [weighted continuum formulation](theory.md) makes that distinction explicit. The extended calculations preserve the original grid as an immutable reference, add the original RF within-pair spacings 0.415, 0.230, 0.240 and 0.265 ℓ, and separately screen four resource conventions. Every original within-spacing, interpair spacing, field ratio and count is retained.

For identical normalized response-site weights $`\nu_i=\nu`$, denote the total structural weight and integrated charge-sensitive tag budget by

```math
W=\sum_i \nu_i,\qquad Q_t=\sum_i \nu_i t_i .
```

These are model resources, not measured masses, electric charges, electrostatic energies or powers. For N sites, equal weight $`\nu=2/N`$ holds the total structural response at the two-site value. If there are n_L and n_H sites with low and high tags and field proxy ratio r, use $`t_H=r^2t_L`$. For fixed weighted tag budget $`Q_t=0.4`$,

```math
t_L=\frac{0.4}{\nu(n_L+n_H r^2)},\qquad t_H=r^2t_L.
```

| Resource policy | Structural weights | Tag constraint | Meaning |
|---|---|---|---|
| unit_pair | ν = 1 per site | 0.4 per complete pair | More sites add more response weight and more tag budget. |
| unit_total | ν = 1 per site | Raw tag sum 0.4 | More sites still add structural response weight. |
| fixed_structure_raw_total | ν = 2/N | Raw tag sum 0.4 | Both raw totals are fixed, but integrated weighted tag budget falls as N increases. |
| fixed_structure_weighted_total | ν = 2/N | Weighted tag sum 0.4 | Integrated structural and tag resources both held at the two-site values. |

The last policy is a controlled model comparison of redistributing fixed integrated resources. It does not assert equality of real energy or a physical material's response. In particular, a sequence of alternating point sites is not necessarily a convergent discretization of a specified physical material; a continuum limit needs an explicitly fixed spatial response density and independently measured charge-sensitive density, with the quadrature weights derived from them.

### Fixed end-to-end spatial extent

To distinguish more sites from changing the footprint, the extension also varies site count while holding the first-to-last response-site center span at 0.45, 3.75 or 8 ℓ (three **fixed lengths in units of the same hypothetical interaction range**, not measured physical dimensions). For each span S and sampled interpair/within-pair spacing ratio q, compute the within-pair spacing

```math
s=\frac{S}{\lfloor N/2\rfloor + \lfloor(N-1)/2\rfloor q},\qquad g=qs .
```

Samples use q = 0.125, 0.25, 0.5 and 1 (except a single pair, which has no interpair distance), plus the original three field ratios. Both fixed-structure policies are evaluated. These comparisons may favor different counts than the variable-span study. All site counts are identical to the original adjacent-count screen, including 49 as an outside-boundary neighbor comparison only. A finite grid is not a global optimization.

### Legacy RF presets and constitutive-law sensitivity

The four original RF static layout presets are explicitly evaluated at their exact historical spacing values, not mistaken for the updated screen's optima. The earlier 24-site RF static 8:1 example used 0.265 ℓ within a pair and 0.05 ℓ between pairs; it is distinct from the previous 0.30 ℓ grid candidate. These are fixed illustrative examples. Static results and RF time-dependent results have different mathematical hypotheses and must not be multiplied together.

The original 24-site constant-per-pair example reached peak quadratic invariant u of about 3.31, and the 48-site example about 4.17. Large u is **not independently known to lie in the leading cubic gap law's physical validity range**. To probe model sensitivity, the extension evaluates the selected refined candidates with the leading gap, relative axis orientations of 30° and 90°, a changed drive gate, and alternative hypothetical gaps

```math
w=Gv(1+c u),\qquad w=\frac{Gv}{1+d u},
```

with c = ±0.1 and d = 0.25 or 1. The higher-order fractions |c|u and peak u are retained in the numeric records so readers can see whether the perturbations are small. These are stress tests of mathematical assumptions, neither measured response functions nor proposed field mechanisms. Do not interpret a leading-model gain as robust if a reasonable unexplored constitutive change suppresses it or changes its sign.

### Native extended results

The independent native preflight evaluated 8,874 candidates and passed all 50 selected fine-grid comparison and resource checks. Maximum absolute direct-summation versus prefix/suffix residual was 5.43 × 10⁻¹⁶. The following numbers are multiples of the same **tiny two-site unit-per-pair reference** (0.00002477147937 dimensionless). Each entry is the highest refined result within its shortlisted grid group and is not a universal optimum.

| Sites | Unit / per pair | Unit / total raw tag | Fixed W / raw tag | Fixed W / weighted tag | Fixed W / weighted tag / span 3.75ℓ |
|---:|---:|---:|---:|---:|---:|
| 2 | 1.00 | 1.00 | 1.00 | 1.00 | 0.01427 |
| 8 | 170.0 | 47.30 | 0.07691 | 0.27265 | 0.02718 |
| 12 | 342.0 | 61.49 | 0.03049 | 0.16150 | 0.02177 |
| 24 | 504.4 | 43.48 | 0.00432 | 0.04568 | 0.01218 |
| 48 | 526.8 | 22.37 | 0.000255 | 0.00538 | 0.00630 |

This is a substantial qualification of the apparent layer-count amplification. At fixed structural response weight W and weighted tag sum, the best sampled 48-site relative response is only about 0.54% of the extended two-site reference despite the 526.8× unit-per-pair ratio. At fixed 3.75ℓ span, the 8-site result is about 1.90 times the two-site result **at that same span and resource convention**, while the 48-site result is about 0.44 times it. Neither comparison is a measured response, actual material mass or electrical power; the mathematical weights require a physical mapping.

The 24- and 48-site unit-per-pair winners now both use the earlier within-pair spacing 0.265ℓ, with 0.05ℓ between pairs. The 24-site winner reaches normalized force 0.01249582 at peak u≈3.81; the 48-site winner reaches 0.01304874 at peak u≈5.05. Doubling from 24 to 48 sites within this convention adds only about 4.4% in computed normalized force. Both high peak invariants are uncalibrated; the added higher-order terms are not necessarily perturbatively small. On the fine grid, the illustrative saturation w=v/(1+u) changes the 48-site result from 0.01304217 to 0.00559157 (42.9% of the unsaturated calculation). This demonstrates sensitivity to an unknown constitutive branch, not a measured saturation effect.

### Extended reproducibility and outputs

The new code uses the same conditional force law but an independent prefix/suffix exponential-sum quadrature implementation. It compares selected fine-grid results to the original direct site summation; checks spatial refinement, mirror reversal, stationary gate-off numerical residuals, the half total-variation bound and weighted resource identities. The baseline common to the new graphic is the best sampled two-site, unit-per-pair response from the extended screen. It is **not** a force measured from a plate. All absolute-normalized signed force values are available alongside ratios, so small denominators can be identified.

- [Extended full screen CSV](../results/geometry-extended-screen.csv)
- [Extended best-candidate CSV](../results/geometry-extended-best.csv)
- [Extended constitutive and orientation sensitivity CSV](../results/geometry-extended-sensitivity.csv)
- [Extended assumptions, fine-grid checks and legacy-preset audit JSON](../results/geometry-extended.json)

No experimental calibration or force magnitude follows from these studies. The comparison ledger remains descriptive; neither its reported quantities nor the prior newton-scale extrapolations are used in this computation.

## Reproduction and independent tests

From the repository root (replace PATH with a fresh directory):

    python scripts/reproduce_geometry.py --output-dir PATH
    python scripts/reproduce_geometry.py --output-dir PATH --verify

The second invocation compares the preserved original screen against its committed references with documented tolerance. The extended grid and revised guide are generated separately into a fresh output directory (replace PATH2):

    python scripts/reproduce_geometry_extended.py --output-dir PATH2
    python scripts/reproduce_geometry_extended.py --output-dir PATH2 --verify

The extended verifier compares the new CSV/JSON records with their committed references. For the current native execution status, see the [build record](../pdfs/README.md); no native execution should be inferred solely from this source documentation. The code uses the Python standard library; no fitted experimental input or randomness. See [validation](validation.md) for independent calibration, randomized mirrored configurations, nulls, matched resource and uncertainty requirements. In a physical experiment preregister spacing and total tag/charge/power conventions independently, measure local electrical states and field range, include gate-off and reversal controls, and freeze predicted signs and ratios before revealing force readings. A reproducible calculation does not validate the hypothesized interaction.
