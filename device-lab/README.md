# DM-CONVERGE Device Lab

**[Open the 3D designer](https://keyare.github.io/Buhler-PT/)** · [View or download index.html](index.html)

This browser calculator compares devices using a simplified thermal pressure model from DM-CONVERGE. It estimates how a hypothetical incident population could transfer momentum. No dark particle population or force response has been established. Sustained thrust requires a maintained imbalance and an external momentum partner.

## Compare spacing across 1–48 layers

**[Study, equations and all test results](study/README.md)** · [Summary CSV](study/summary.csv)

Open **Sweep** to vary within-pair and inter-pair spacing independently or alternate gap sizes on shared plates. Set the grid, voltage, bend, overlap range and charge weighting. **Run 1–48** evaluates the whole grid, keeping the selected particle mix fixed. Switch the ranking between absolute collective response and pressure, inspect signed values and choose **Use** to load a result. The sweep can export every trial including rejected rows.

The collective score C uses the squared bound charge densities and physical positions on the faces of each gap. The optional driven-bath scale and the original flight pressure are separate, uncalibrated trials. Never add them. The pressure optimizer and inverse tool retain the flight calculation.

## Design a stack

1. In **Design**, enter 1–48 layers. N layers with shared plates use N + 1 plates. **Separate pairs** uses 2N plates with a spacer between consecutive pairs.
2. Set the length, inner arc width, plate thickness and bend. Choose **Equal gaps** or **Set each gap** to edit the clear dielectric distance for each layer. In **Separate pairs**, use **Set each link** to vary the distances between adjacent pairs.
3. Drag to rotate the 3D view. Tap a gap or the ruler to highlight its exact face positions. Use the arrow buttons to step through every gap, **Detail** to magnify the ruler, or **Edit this gap only** to change a single distance. Use the front, side or top view for alignment. **Spread** exaggerates thin layers for visibility. Numerical dimensions always use the actual geometry.
4. Open **Exact dimensions** to see and export plate positions, radii, arc lengths, chord widths, clearances and pitches. The CSV preserves the calculated values at browser floating-point precision. These dimensions have no manufacturing tolerances.
5. Select **Edit mix**, choose a family and variant, and add more populations if desired. Relative parts of 3 and 1 represent 75% and 25% of a single total density.
6. Select **Limits** to set the minimum gap, minimum plate thickness and maximum terminal voltage. **Optimize pressure** applies the calculated pressure maximum. **Undo** restores the previous design.

Use **Pin** to compare against a reference design. **Reverse design** samples a common spacing for all gaps and links, angles and layer counts to find compact matches to a target force. Unlike the fixed-count optimizer, this is a sampled search. One force alone cannot determine a unique design, population or location. **Readings** uses synthetic data. Scenario export, import and calculations run locally.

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

## Particle inputs

| Selection | Variants | What the model uses |
| --- | ---: | --- |
| Dark hydrogen · M313256 | 31 | Fixed-coupling hydrogen-like group, including the default |
| Dark hydrogen · G407521 | 32 | A second coupling choice |
| Dark hydrogen · G313313 | 32 | A third coupling choice |
| Dark hydrogen · G754657 | 37 | A group with a 10 to 1 constituent mass ratio |
| Dark hydrogen, dark helium, dark water, dark ammonia, dark hydroxyl and dark methylidyne | 6 | Separate exploratory analog profiles |

The first four groups supply hypothetical masses, transition energies, 2P lifetimes and weak-field limits. Different couplings in one mix are a hypothetical coexistence assumption. The independent profiles in the last row use **ordinary analog masses and field-free state lifetimes** as substitutes for unknown dark values. The word “dark” labels the hypothesis. It does not identify an observed species.

For the analog profiles the lifetime is the reciprocal of the assumed zero-field rate, averaged over the upper magnetic states where applicable. Their 62.0612 MV/m cap is the upper end of an illustrative field comparison, calculated as 25 kV × 16 / [6.35 mm × (1 + 15 × 0.001)]. It has no standing as a physical weak-field or safety limit. Mixed cases take the lowest cap. See the embedded table in [index.html](index.html) for the inputs.

The model uses a common encounter curve for all populations. For very long lifetimes the pressure-survival factors can be nearly identical. Such ties follow from the model assumptions. The calculator does not solve the individual Hamiltonians or the complete scattering, quenching, decay and replenishment cycle.

## Geometry and force

Each layer is a flat slab or concentric sector extruded through length L. The model integrates the normal over the area. Symmetry cancels transverse components, leaving the axial component. It neglects end and edge fields, supports, trapped charge, leads and finite material effects.

With bend θ in radians, first arc width W, gaps gⱼ and plate thickness t, the radial depth is D = Σgⱼ + (M + 1)t. Here M counts all dielectric intervals, including any uncharged spacers. The innermost plate starts at radius Rᵢ = W/θ − t and the outer face ends at Rₒ = Rᵢ + D. The outer span is 2Rₒ sin(θ/2), the height is D + 2Rᵢ sin²(θ/4) and the occupied sector volume is Lθ(Rₒ² − Rᵢ²)/2. At zero curvature the dimensions are W, L and D. All three external dimensions must fit 255 mm.

The thermal calculation weights the incident flux by normal momentum. The pressure scale of a perfectly reflecting face is n₀kT. The field-free survival factor S(d) decreases with distance. Mixtures average S using the selected number fractions. A shared inlet counts each arriving particle once. Independent inlets require a fresh supply for each biased gap, including a biased spacer. The **Equations** tab gives the field, survival, geographic and force formulas.

## Why Optimize finds the model maximum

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

With **Reset**, M313256 at 77 K retains 79.77% of incident pressure after 1 mm of field-free flight. At the default assumed density and 25% directional efficiency, the three-layer example gives 126.97 µN. **Optimize** with the default limits gives approximately 1,377.76 µN for the same mix and supply. Setting zero imbalance gives zero pressure thrust. The separate driven-bath trial assumes its own fixed drive. These numbers illustrate the model. No thrust measurement is implied. The optimum uses idealized 1 µm gaps and plates. Breakdown, tolerances, mechanical feasibility and net lift remain unverified.
