# Spatial geometry, response-tag contrast and collective overlap

This supplement asks how the dimensionless response in the [core theory](theory.md) changes when the same total response weight is distributed over more points. All inputs are synthetic. The result depends strongly on which quantities are held fixed.

## What is collective overlap?

Each hypothetical response site contributes a profile with an unknown range. Overlap means that several profiles are appreciable in the same region. Their tensors add before the nonlinear invariants are evaluated, so the response can exceed or fall short of the sum of separate contributions. The shape of the resulting path through the invariants matters. Closeness alone does not guarantee enhancement.

## Definitions and mathematical calculation

A site is a mathematical point with weight νᵢ. The hypothetical tensor is

```math
H(z)=A_0\sum_i \nu_i e^{-|z-z_i|/\ell}(D_i+t_i P).
```

The original screen assigns unit weights, identical transverse axes and alternating low and high tags. Let L and H be the summed exponential amplitudes of the two groups, including A₀ and weights. Here H denotes the high-tag amplitude wherever it appears without an argument. With relative transverse angle ψ, the invariants follow from

```math
q=L^2+H^2+2LH\cos(2\psi),\quad y=t_L L+t_H H,
```

```math
u=\frac{q+y^2}{2},\quad v=\frac{y(y^2-3q)}{3\sqrt6}.
```

The stationary calculation uses w = Gv and a gate b = 2 atanh(tanh(βu)tanh(δ)). The occupancy and longitudinal integral are

```math
p=\frac{1}{1+e^{-(w+b)}},\qquad \mathcal F=-\int(p-\tfrac12)\,\frac{dw}{dz}\,dz.
```

The subtraction uses the equal far-end values of w. All quantities are dimensionless. The illustrative parameters are G = β = δ = 1 and A₀ = 0.25. We express lengths in units of the unknown range ℓ. An absolute force would require independent calibration of density, energy scale and interaction area.

## Finite sample and quadrature

1. For N points with alternating tags L and H, the zero-based coordinate of point i is floor(i/2)(s+g)+(i mod 2)s. Odd N leaves one unmatched L point. The sample includes 2, 3, 7, 8, 9, 11, 12, 13, 23, 24, 25, 47, 48 and 49 points to check sensitivity to adjacent counts.
2. The original grid covers s/ℓ ∈ {0.10, 0.20, 0.30, 0.45, 0.65, 1.0}, g/ℓ ∈ {0.05, 0.15, 0.30, 0.60, 1.20} and an amplitude ratio r ∈ {1.5, 3, 8}. A single pair has no interval g. The tag ratio is r² by assumption.
3. With a **fixed per-pair tag proxy**, the two tags sum to 0.4 per complete pair and an unmatched point contributes its own tag. With a **fixed total tag proxy**, all tags sum to 0.4. These conventions give 2,376 samples in total.
4. Midpoint quadrature splits the integral at every kernel cusp. The initial maximum step is 0.09ℓ with 12ℓ tails. The five largest signed responses in each group are recalculated at 0.025ℓ with 16ℓ tails. Tables report the largest of these refined values. This finite search establishes no global optimum.
5. The 2, 8, 12, 24 and 48-point cases undergo further checks at 0.0125ℓ with 20ℓ tails. These include the gate-off null, reflection and the half total-variation bound. Variations in amplitude, range, axes, tag ratio, gate and higher-order gap probe model sensitivity.

## Original finite-grid numerical results (revision 3.51.1 preserved)

| Response sites | Per-pair tag proxy (× two-site baseline) | Total tag proxy (× two-site baseline) |
|---:|---:|---:|
| 2 | 1.0 | 1.0 |
| 8 | 168.4 | 46.7 |
| 12 | 333.6 | 60.0 |
| 24 | 495.7 | 43.3 |
| 48 | 517.0 | 22.3 |

The denominator is a small synthetic response of 0.0000247018. The per-pair convention adds tag weight as N increases. The total-tag convention still adds one unit of structural weight per additional point. Neither holds physical resources constant. At fixed per-pair tags, the 24-point response is about 95.9% of the 48-point response. At fixed total tags, the largest of these five responses occurs at 12 points. Adjacent-count tests give no general rule favoring odd or even N.

## How to read the results

Each convention has its own [refined results](../results/geometry-best.csv). Use the signed response F alongside each ratio to see how the denominator affects the comparison. The [full grid](../results/geometry-screen.csv), [sensitivity table](../results/geometry-sensitivity.csv) and [study record](../results/geometry-study.json) document the inputs, variations and checks.

## Structural weight, tag budget and numerical resolution

Adding points to represent a fixed response density should preserve its integrated weight. The [weighted continuum formulation](theory.md) makes this distinction explicit. The extended calculation retains the original grid and adds four s/ℓ values from the RF calculation (0.415, 0.230, 0.240 and 0.265). It compares four resource conventions.

For identical normalized response-site weights $`\nu_i=\nu`$, denote the total structural weight and integrated charge-sensitive tag budget by

```math
W=\sum_i \nu_i,\qquad Q_t=\sum_i \nu_i t_i .
```

For N points, equal weight ν = 2/N fixes the integrated structural response at the two-point value. For n_L low and n_H high tags and amplitude ratio r, take t_H = r²t_L. A fixed weighted tag budget of 0.4 then gives

```math
t_L=\frac{0.4}{\nu(n_L+n_H r^2)},\qquad t_H=r^2t_L.
```

| Resource policy | Structural weights | Tag constraint | Meaning |
|---|---|---|---|
| unit_pair | ν = 1 per site | 0.4 per complete pair | More sites add more response weight and more tag budget. |
| unit_total | ν = 1 per site | Raw tag sum 0.4 | More sites still add structural response weight. |
| fixed_structure_raw_total | ν = 2/N | Raw tag sum 0.4 | W and the raw tag sum are fixed, but the weighted tag budget falls as N increases. |
| fixed_structure_weighted_total | ν = 2/N | Weighted tag sum 0.4 | Integrated structural and tag resources both held at the two-site values. |

The last policy holds both integrated model resources fixed. Physical energy, mass and power remain unknown. Establishing a continuum limit would also require fixed spatial densities for the structural and charge-sensitive contributions and quadrature weights derived from those densities.

### Fixed end-to-end spatial extent

The second grid holds the span S from the first to the last point fixed at 0.45, 3.75 or 8 ℓ. Using q here for the interval ratio g/s gives

```math
s=\frac{S}{\lfloor N/2\rfloor + \lfloor(N-1)/2\rfloor q},\qquad g=qs .
```

The sample uses q = 0.125, 0.25, 0.5 and 1 for more than two points, the same three amplitude ratios and both fixed-structure policies. The 49-point case checks sensitivity to one point beyond 48.

### RF reference profiles and sensitivity to the gap law

The extended calculation evaluates the four original RF reference profiles separately. For example, the 24-point RF profile used a value of s absent from the original static grid. The two calculations use different time evolution. Multiplying their response ratios would have no basis in the model.

Peak u in the original per-pair calculations reached about 3.31 for 24 points and 4.17 for 48 points. The physical range of validity of the leading cubic gap law is unknown. The extended calculation tests the leading gap with alternative transverse angles of 30° and 90°, a changed drive gate and two alternative gap laws

```math
w=Gv(1+c u),\qquad w=\frac{Gv}{1+d u},
```

with c = ±0.1 and d = 0.25 or 1. The numerical records include peak u and the maximum fraction |c|u as a check on the size of the higher-order correction.

### Extended results

The extended calculation evaluated 8,874 samples and passed 50 fine-grid comparisons and resource checks. The largest absolute difference between direct summation and the prefix/suffix calculation was 5.43 × 10⁻¹⁶. The table uses the same small denominator for every column, the extended two-point unit-per-pair response of 0.00002477147937.

| Sites | Unit / per pair | Unit / total raw tag | Fixed W / raw tag | Fixed W / weighted tag | Fixed W / weighted tag / span 3.75ℓ |
|---:|---:|---:|---:|---:|---:|
| 2 | 1.00 | 1.00 | 1.00 | 1.00 | 0.01427 |
| 8 | 170.0 | 47.30 | 0.07691 | 0.27265 | 0.02718 |
| 12 | 342.0 | 61.49 | 0.03049 | 0.16150 | 0.02177 |
| 24 | 504.4 | 43.48 | 0.00432 | 0.04568 | 0.01218 |
| 48 | 526.8 | 22.37 | 0.000255 | 0.00538 | 0.00630 |

Holding structural weight W and weighted tag sum fixed changes the interpretation. The 48-point response is only about 0.54% of the extended two-point reference. The 526.8× ratio comes from allowing both model resources to grow. For a comparison **at the same span** of 3.75ℓ, divide the last column by 0.01427. The 8-point ratio is then about 1.90 and the 48-point ratio about 0.44.

At unit weight with fixed per-pair tags, the 24-point response is 0.01249582 at peak u ≈ 3.81. The 48-point response is 0.01304874 at peak u ≈ 5.05, an increase of only 4.4%. At these peak values, higher-order terms need not be small. On the fine grid the alternative gap w = v/(1+u) changes the 48-point response from 0.01304217 to 0.00559157, or 42.9% of its original value. This illustrates the sensitivity to an unknown constitutive law.

### Extended reproducibility and outputs

The extended code implements the same conditional force law with an independent prefix/suffix summation of the exponential kernels. It compares selected fine-grid results with direct summation and checks spatial refinement, reflection, the stationary gate-off null, the half total-variation bound and both weighted resource identities.

- [Extended full screen CSV](../results/geometry-extended-screen.csv)
- [Extended best-candidate CSV](../results/geometry-extended-best.csv)
- [Extended constitutive and orientation sensitivity CSV](../results/geometry-extended-sensitivity.csv)
- [Extended assumptions, fine-grid checks and legacy-preset audit JSON](../results/geometry-extended.json)

All ratios compare synthetic calculations. No measured force enters the normalization.

## Reproduction and independent tests

Run the scripts from the repository root with fresh output directories PATH and PATH2.

    python scripts/reproduce_geometry.py --output-dir PATH
    python scripts/reproduce_geometry.py --output-dir PATH --verify

The second invocation checks the original screen against the committed references within numerical tolerances. The extended grid has a separate check.

    python scripts/reproduce_geometry_extended.py --output-dir PATH2
    python scripts/reproduce_geometry_extended.py --output-dir PATH2 --verify

The extended verifier checks the generated CSV and JSON records against their committed references. Both scripts use the Python standard library with deterministic inputs. See [validation](validation.md) for independent calibration, null tests, matched resources and uncertainty requirements. Numerical reproducibility alone cannot establish the proposed interaction.
