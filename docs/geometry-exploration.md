# Spatial geometry, response-tag contrast and collective overlap

This separate computational supplement explores the conditional PT3.51 model, not a proposed device or calibrated physical thrust. The independent [core theory](theory.md) does not rely on the [public comparison ledger](comparison-data.md). The measured reports in that ledger are not used to select or normalize the geometry.

![Computed layout guide](../figures/pt351-plate-configuration-guide.svg)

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

## Selected numerical results

| Response sites | Per-pair tag proxy (× two-site baseline) | Total tag proxy (× two-site baseline) |
|---:|---:|---:|
| 2 | 1.0 | 1.0 |
| 8 | 168.4 | 46.7 |
| 12 | 333.6 | 60.0 |
| 24 | 495.7 | 43.3 |
| 48 | 517.0 | 22.3 |

These ratios use the small synthetic reference force 0.0000247018. They must not be interpreted as physical improvements, power efficiency, or multiplied by measured thrust. The fixed-per-pair convention permits a larger total tag sum as site count increases, and the fixed-total convention still adds unit structural response weight at every additional site. Neither is a comparison at equal total material, stored electrical energy or drive power. The results demonstrate strong model sensitivity to the chosen geometry and normalization; in this sampled family the 24-site case already achieves about 95.9% of the 48-site normalized force at fixed per-pair tags, while the 12-site case is the largest among these five under fixed total tags.

## How to read the results

The [layout guide](../figures/pt351-plate-configuration-guide.svg) reports lengths in ℓ units, relative field-magnitude proxy and model force as a **multiple of a two-site reference** optimized within the same search and resource convention. The fixed-total panel uses its own chosen configuration rather than simply rescaling the fixed-per-pair one. The [best-candidate table](../results/geometry-best.csv) includes both configurations and the signed dimensionless force. The [screen](../results/geometry-screen.csv) contains every coarse candidate; the [sensitivity table](../results/geometry-sensitivity.csv) shows changes from the refined reference; the [study record](../results/geometry-study.json) includes assumptions, checks and best candidates.

**How would this model increase thrust?** The model suggests systematically testing the spatial separation, charge-sensitive tag contrast, material orientation and number of calibrated active response sites, not merely stacking more material. Whether the same change increases real thrust is an experiment.

**Odd or even?** There is no general theorem that either wins. The alternating construction leaves an unmatched group for odd N; compare adjacent counts in each resource convention and preserve total absolute electrical preparation in experimental comparisons. The results apply to this family, not every possible stack.

**How high can 48 plates get?** No absolute value follows from PT3.51 without a calibrated site mapping, interaction range, and force normalization. Reported external force values do not establish these parameters. A prior extrapolation to a numerical force in newtons is not supported by this model and has been withdrawn.

**How can gaps and dimensions be assigned?** If an independent range measurement is later available, a nominal normalized interval s can be converted to sℓ. Until then these are mathematical site-center spacings, not a manufacturing drawing or clearance recommendation.

## Reproduction and independent tests

From the repository root (replace PATH with a fresh directory):

    python scripts/reproduce_geometry.py --output-dir PATH
    python scripts/reproduce_geometry.py --output-dir PATH --verify

The second invocation compares numeric output against committed references with documented tolerance. The code uses the Python standard library; no fitted experimental input or randomness. See [validation](validation.md) for independent calibration, randomized mirrored configurations, nulls, matched resource and uncertainty requirements. In a physical experiment preregister spacing and total tag/charge/power conventions independently, measure local electrical states and field range, include gate-off and reversal controls, and freeze predicted signs and ratios before revealing force readings. A reproducible calculation does not validate the hypothesized interaction.
