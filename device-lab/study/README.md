# DM-CONVERGE | Charged-face spacing, 1–48 layers

[Open Paddle](https://keyare.github.io/Buhler-PT/) · [Summary by layer count](summary.csv) · [All trials, including exclusions](raw/) · [Calculator guide](../README.md)

**The calculation gives no universal 24-layer optimum.** A flat stack with two alternating gap widths has a symmetry that cancels its signed collective response for odd counts. At 24 layers that cancellation can disappear. Curvature or a different gap sequence changes the symmetry.

## Matched comparison

Each row uses a 70 × 100 mm flat stack, 0.5 mm plates, 5 kV, 1 mm overlap range, shared plates, and the same 0.75 and 1.50 mm alternating gaps, starting with 0.75 mm. A sign indicates the order of the charge profile. Reversing the geometry reverses the score in this case. Switching all voltage signs leaves it unchanged.

| Layers | Collective C, matched total | C, unit weight per face | Pressure model, µN |
|---:|---:|---:|---:|
| 2 | −3.206724 × 10⁻⁶ | −1.016866 × 10⁻⁴ | 133.13956 |
| 23 | 0 | 0 | 139.76133 |
| 24 | −1.862281 × 10⁻¹¹ | −1.466130 × 10⁻⁴ | 139.76133 |
| 25 | 0 | 0 | 139.76133 |
| 48 | −5.819627 × 10⁻¹³ | −1.466130 × 10⁻⁴ | 139.76133 |

With fixed total weight, the largest |C| in this flat alternating-gap series occurs at two layers, with widths 0.75 and 1.50 mm in either order. With constant weight **per face**, larger even stacks reach a plateau. The values at 24 and 48 differ by less than numerical resolution. The common inlet in the separate pressure model is nearly depleted after the early gaps, so adding late layers makes little difference. None of these scores establishes measured thrust or an optimal build.

With separate pairs and identical repeating layer and link spacings A and B, the ordered flat sequence is A, B, …, A. This is mirror symmetric for any count, even when the spacers are biased and A ≠ B. All eligible flat cases of this kind gave C = 0. At 60° bend, face areas and charge densities vary along the stack. For the same alternating shared-plate test the 23, 24 and 25 layer scores become +2.443 × 10⁻¹³, −1.840 × 10⁻¹¹ and +1.849 × 10⁻¹³. Arbitrary per-gap changes can also break the symmetry.

## Grid and controls

The 36 series contain **163,768 trial rows**. The geometry and model field limits admit **109,926** and exclude **53,842**. The count includes repeated controls across series. All 48 counts have eligible cases at 5 kV in every series. The 25 kV cases retain the same guard and size checks, so some large counts have no eligible spacing. Excluded rows carry blank results.

Each independent gap axis samples 0.75, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5 and 6.35 mm. Two-axis layouts test the Cartesian product for counts 2–48. One layer has no B interval. Every run uses a 255 mm cube limit. These are grid comparisons, with no claim of continuous optimization.

| Layout | A | B |
|---|---|---|
| paired | Within each separate pair | Opposite faces between pairs, at full bias |
| flip | Within each separate pair | Neutral link, equal potential control |
| alternate | Shared plates, odd layers | Shared plates, even layers |
| uniform | Shared plates, all gaps in parallel | Unused |
| series | Shared plates, all gaps in series | Unused |

All five layouts use 0° and 60° bends, 5 and 25 kV terminal bias, matched total weight and 1 mm range. The paired and alternate layouts at 5 kV also use 0.5 and 2 mm ranges at matched total, then unit per face and fixed charge reference at 1 mm. The range is a sensitivity assumption independent of the particle flight length. The fixed reference preserves absolute voltage dependence.

The inlet contains the M313256 scenario at 77 K and 10²⁰ m⁻³. The initial path is 1 mm. The [pressure calculation](../README.md) uses one shared supply, aligned responses, field half-response 4 MV/m, efficiency 25%, relative permittivity 3.5 and no site correction. The field cap is about 7.549 MV/m. This cap is a model constraint. Breakdown and operating safety have not been evaluated.

## Reproduce

Run from the repository root with Node.js (tested with v24). No third-party packages are needed.

```sh
node device-lab/study/tests.cjs
node device-lab/study/run.cjs
```

The tests compare [model.cjs](model.cjs) with the embedded calculator source, verify archived scores and symmetry, then compare an independent direct line integral using the face table against area quadrature in 60 cases. The largest difference was 3.59 × 10⁻¹⁸ or less. Across the grid the maximum absolute change from six to twelve nodes was 6.80 × 10⁻¹³ or less. These checks test numerical agreement. The geometry-to-response mapping is conjectural.

In Paddle choose **Sweep**, select the layout, choose **5 kV · flat test**, then **Run 1–48** to repeat the baseline with the default design. **Use** applies one tested geometry. Edit individual spacings in **Plate study**. The plate study **Optimize pressure** control uses its own fixed-count pressure objective.

In [summary.csv](summary.csv) each series has 48 rows. A zero best C with blank A and B indicates complete cancellation for that count. Empty best C means no eligible case. Columns ending in C describe the largest absolute collective response. Columns ending in P describe the largest absolute pressure thrust. The table retains the signed values. Exact ties select the first sampled configuration. Differences within integration error or rounding do not identify a unique winner. The interactive sweep flags ties within 10⁻¹⁰ relative or the sum of both quadrature changes, whichever is larger.

In [raw](raw/) the filename encodes layout, kV, bend in degrees, range in mm and weighting. Each gzip file contains a UTF-8 CSV. The column `order_signed` is dimensionless, `pressure_uN` uses the flight model, and `uniform_trial_uN` uses the alternate maintained bath below. `peak_tag` above 0.4 identifies extrapolation. `quadrature_delta` is the absolute score change on refinement. A neutral link is included in the dimensions and carries zero ideal charge.

## Modeling boundary

The two calculations use the same geometry, capacitance, charge distribution and eligibility checks. The collective score is not a gain factor. For a separate sensitivity calculation the [stationary response law](../../docs/theory.md) is evaluated under the assumptions Θ = kT, ρ = n₀G, constant projected inlet area A₀ and externally maintained drive δ = 1. This gives a trial axial force in µN of 10⁶ n₀ G kT A₀ C. The projection is an approximation for bent stacks. This trial excludes directional site projections and fresh inlets. It has no efficiency, survival, collision or depletion term, so setting the pressure efficiency to zero does not disable this separate drive. The two outputs cannot be added. A closed static stack gains no net sustained thrust from its own electrostatics.

### Collective charge order

The calculator applies the [aligned overlap equations](../../docs/geometry-exploration.md) to the actual positions of interfaces along the stack normal. For each dielectric interval, including a link between neighboring pairs, the two gap-facing surfaces supply two sites. The ordered distances alternate between the actual clear gap and the intervening plate thickness. M dielectric intervals give n = 2M sites. A physical layer count of 24 therefore differs from a historical computation with 24 abstract response sites.

Cⱼ denotes capacitance, while C without a subscript denotes the dimensionless score. Each face has magnitude σᵢ = (1 − 1/εᵣ) Cⱼ |ΔVⱼ| / Aᵢ for the ideal bound surface charge in SI units. Aᵢ uses the actual face arc length times extrusion length. A zero-field face retains structural weight but has zero electrical tag. Interactions depend on σᵢ². Reversing all voltages alone leaves the score unchanged. This map assumes the scalar response kernel can overlap across intervening material. It does not represent an unscreened electrostatic field through a conductor.

| Convention | Structural weight ν | Tag tᵢ |
| --- | --- | --- |
| Fixed total | 2/n | 0.2 σᵢ² / mean(σ²) |
| Unit per face | 1 | 0.2 σᵢ² / mean(σ²) |
| Fixed charge reference | 2/n | 0.2 (σᵢ/σref)² |

Here σref = ε₀(3.5 − 1) × 6.25 MV/m ≈ 138.347 µC/m² is a chosen reference. The normalized conventions remove a common nonzero voltage scale. All-zero charge gives zero tags in every convention. Values above t = 0.4 exceed the historical tag span. High overlap amplitudes can likewise leave the useful range of the leading cubic law. The interaction range ℓ is an independent hypothesis in mm. A shared decay length of 1 mm is illustrative.

With x = z/ℓ, aᵢ = 0.25ν exp(−|x − xᵢ|), X = Σ aᵢ and Y = Σ tᵢ aᵢ, the aligned kernel is

    u = (X² + Y²)/2
    w = Y (Y² − 3X²)/(3√6)
    b = 2 atanh(tanh(u) tanh(1))
    P = 1/[1 + exp(−w − b)]
    C = −∮ (P − 1/2) dw

**C is dimensionless.** There is no measured coupling from this stationary response to the DM-CONVERGE momentum budget. C vanishes for constant tags and for mirror-symmetric profiles. Reflection of an asymmetric stack reverses its sign. The squared-charge mapping and the coexistence of the two mechanisms are hypotheses.

### Numerical evaluation

The solver uses exponential prefix and suffix sums, then closes each interval in (X,Y) space by rays to the origin. These closures cancel in the total. Green’s theorem gives an interval contribution

    ∫ X (X² − 3Y²) (X Y′ − Y X′)/√6 ×
        [∫₀¹ t⁴ (∂P/∂u)(t²u,t³w) dt] dx .

The derivative holds w fixed. The determinant is constant on each interval. For left and right exponential contributions with endpoint values (A,B) and (C,D), separated by distance d in units of ℓ, the determinant is 2 exp(−d)(AD − BC). Exterior tails are radial and give zero closed area. The reported gap and plate contributions are a mathematical decomposition of C. They do not localize the mechanical reaction. The bound is a conservative upper estimate of ½∫|dw| obtained by summing absolute variations of individual cubic exponentials.

Composite Gauss–Legendre integration uses six nodes per coordinate and twelve in refinement mode. It omits radial contributions above t²u = 25 and spatial tails more than 60 ranges from both endpoints. The absolute change on refinement diagnoses numerical sensitivity. It does not bound physical error.

The original midpoint procedure at step 0.025 and tails 16 reproduces all 28 rows of [the archived grid](../../results/geometry-best.csv) within 2.75 × 10⁻¹⁶ in absolute score. The historical 24-site example gives 0.01224531321 by that convention and 0.01224400803 with refined area integration. Neither assigns a 24-layer preference to the physical device.
