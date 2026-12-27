# DM-CONVERGE Device Lab

**[Open Device Lab](https://keyare.github.io/Buhler-PT/)** · [View or download index.html](index.html)

DM-CONVERGE investigates whether scattering, quenching and decay could transfer momentum between particles and a dielectric device. Device Lab uses the thermal survival and pressure calculations from that research to compare geometries. It does not solve the complete interaction cycle.

## What determines the result?

| Input or calculation | How Device Lab uses it |
| --- | --- |
| M313256 family | Each of 31 hypothetical variants has a transition energy and an excited-state lifetime. At fixed coupling the model scales mass with transition energy and the weak-field limit with its square. |
| Thermal flight | Faster particles carry more momentum and are more likely to cross a given distance before decay. The model integrates over normal speeds to estimate the fraction of pressure that survives. |
| Pressure budget | A one-sided, perfectly reflecting surface sets the scale of the incident pressure at n₀kT. A shared inlet supplies the stack once. Fresh supply assumes an independent inlet for each gap. |
| Geometry | Gap width, plate curvature, wiring and layer order affect the peak field, projected area and sequence of encounters. Estimates are withheld above the weak-field limit. |
| Assumptions | Particle density, directional efficiency, field response and site effects need independent measurements. The trial encounter curve does not predict scattering or quenching rates. |

## Try the default scenario

Select **Reset** and open **Stack & results** on a phone. At 77 K, the default M313256 lifetime of 4.378 μs gives a half-pressure distance of **3.295 mm**. After 1 mm of field-free flight, **79.77%** of the incident pressure remains. This percentage weights particles by momentum.

The default geometry and assumed supply give a pressure-based force ceiling of **566.90 μN**. With the trial encounter curve and 25% directional efficiency, the modeled force is **126.97 μN**. In **Particles**, select **Set zero imbalance** and the force falls to zero. These values illustrate the calculation. No measured thrust is implied.

## Compare designs

Use **Pin** to hold a reference before changing the gap, curvature or layer layout. **Reverse design** searches for dimensions that reach a target under the chosen assumptions. Several configurations can give the same result. A single force reading cannot identify a unique device, particle population or geographic location.

**Equations** gives the formulas and their limits. **Readings** uses synthetic examples. All calculations and file imports run in the browser.
