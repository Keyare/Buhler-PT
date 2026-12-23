# Start here: what PT3.51 proposes

[Repository home](../README.md) · [Glossary](glossary.md) · [Technical preprint (PDF)](../pdfs/Buhler-PT3.51-main.pdf)

**A conditional research proposal by Brad Hammerstron, independent researcher.** The equations were motivated by Charles Buhler's publicly presented proposed equations; PT3.51 develops an independent model, not a validation of Buhler's physical proposal. The [core preprint](../pdfs/Buhler-PT3.51-main.pdf) contains no experimental anomalous-force measurements.

## The central question

Suppose two pieces of electrically prepared material contain the same amount of retained charge but the electrical conditions within the material differ from place to place. If a presently unidentified physical interaction responds to those different internal configurations, could the material's arrangement determine the direction and magnitude of a force?

PT3.51 gives a conditional mathematical answer. It describes how charge preparation, layer arrangement, material direction and an independently driven interaction might combine to create a signed response. It does not yet determine whether the proposed coupling occurs in nature.

![Overview of the hypothesized material response and external interaction](../figures/concept.svg)

Think of the diagram as three separate questions:

1. **Electrical preparation:** Where does charge reside inside the material, and how does that affect its local electrical state? These are measurable quantities.
2. **Response model:** If the unknown interaction has the response assumed in PT3.51, what force pattern would different charge arrangements produce? This is what the mathematical calculation addresses.
3. **Physical completion:** What interaction produces that response, what drives it, and where do the exchanged momentum and energy go? These are the unresolved research questions. No particular candidate field is prescribed.

The useful idea is a **difference test**, not a promise of propulsion: try to change only the internal preparation, then compare the signed response against a frozen prediction and appropriate controls.

## The simplest example

![Idealized A, B and C internal field profiles](../figures/profiles.svg)

The illustration plots the local electric field across three idealized preparations. A and B are constructed to share total trapped charge, charge first moment, boundary fields and electric-field energy in the stated planar model. Internally their fields have a mirror-and-sign relationship, so their squared-field responses can have opposite spatial order. The symmetric C case is a comparison.

![Conditional force-versus-bias result](../figures/bias.svg)

When applied bias is zero and the assumed external drive is maintained, the calculated model response is opposite in sign for A and B and null for C. This plot varies normalized applied field; a positive or negative normalized force identifies a direction, not an absolute force in newtons. No profiles or forces here were measured. A real experiment would need to prepare and verify comparable configurations and exclude alternative causes of a force difference.

See [the full model](theory.md#6-trapped-charge-depth-voltage-and-retention) and [the matched-profile protocol](validation.md#t3-matched-interior-order-at-fixed-boundary-readings).

## Why geometry and RF might matter

- **Internal charge order:** One high-response region followed by one low-response region can have a different calculated result from the reversed order.
- **Spacing and collective overlap:** The model assumes hypothetical interaction regions extending around mathematical response sites. Overlapping regions can reinforce or cancel the combined response. Their actual physical extent, if any, is not known. A numerical site is only a way to represent a response: splitting the same specimen into more computational sites must not create extra physical coupling. Comparisons with more material, more total prepared electrical response, or unchanged overall span must be distinguished.
- **Layer direction:** The preferred direction of a material's response can alter the calculated sign. This is not a universal angle rule for real plates.
- **Radio-frequency (RF) excitation:** A periodic electrical drive could change the timing of responses. Under the additional finite-rate assumptions in the RF supplement, changing relative phase can reinforce, suppress or reverse the calculated force; it does not always increase it.

[Geometry exploration and graphic](geometry-exploration.md) · [RF proposal, graphics, mathematics and tests](rf-stack-control.md)

## What is known, assumed, or still missing?

| Category | Status |
|---|---|
| Conditional equations and numerical checks | Derived or computed for the explicitly stated mathematical assumptions. Reproducible code and reports are supplied. |
| Electrical properties used to prepare and characterize a dielectric | Many can be measured; the proposed mapping from that preparation to the unidentified interaction is not yet established. |
| A new physical interaction and its force | Not established. A physical completion must make quantitative predictions and admit independent tests. |
| Absolute thrust, physical plate dimensions, operating RF frequency, or propulsion efficiency | Not established. The unknown scales and actual electrical apparatus must be characterized first. |
| Peer review | No formal peer review or experimental validation is claimed. |

## Common questions

**Have these equations proved that an anomalous thrust exists?**  
No. A mathematically consistent response can be derived from stated assumptions even if its proposed physical realization is absent. A successful Python reproduction is verification of the calculation, not evidence for a new field.

**What is the hidden field?**  
It remains unidentified. The [missing-field research guide](missing-field.md) and [research criteria](../README.md#the-missing-field-or-force-active-research-objective) describe the effective behavior a candidate interaction needs to explain. They do not select a specific mechanism.

**Can this tell me how much thrust a physical plate stack will produce?**  
Not yet. There are conditional normalized force ratios but no independently established physical force normalization. The [geometry exploration](geometry-exploration.md) identifies layouts in the mathematical model, not a manufacturing plan. Published inventor-reported force numbers, recorded separately in the [comparison ledger](comparison-data.md), are not a calibration dataset.

**Why might an even number of layers work differently from an odd number?**  
An even number can form complete low/high-response pairs in a selected arrangement. An odd number can, but need not, create a symmetric ordering that cancels parts of the model response. Parity alone does not determine force. The relevant tests compare explicitly specified charge order, endpoint conditions, geometry and independent response measurements.

**Does RF always increase force?**  
No. In an original sampled 24-response-site calculation, one phase and normalized rate give 1.870 times that moderate configuration's own static reference. An expanded geometry/RF screen found a candidate with a 2.529-times ratio to its own static reference. Both conditional forces remain below the previously selected strongly imbalanced static example. Their ratios are not universal gains or absolute newton predictions. The new harmonic-waveform study found 2.684 times its own strong static reference for one reflection-even bichromatic case, and 5.210 times its own moderate reference for another. Those values are conditional, and matching mean tags does not establish matched energy, power or peak field. A time-asymmetric waveform can give a nonzero quasistatic mean at equal mean tags, whereas a suitable reflection-even waveform preserves the all-phase quasistatic null. See the [RF study](rf-stack-control.md).

**Does the stationary model tell us how much energy a real device saves?**  
No. In the stationary thermal branch with fixed background rate, drive and energy scale, a conditional inequality bounds local dissipation by the uniform reference dissipation. A smaller local rate of energy dissipation in this calculation is not net energy production or a measure of device efficiency. The bound does not cover periodically driven RF or independently changing rate/drive/energy parameters.

**Do the rotor and quantum supplements identify the hidden interaction?**  
No. They are independent mathematical illustrations of how certain invariants could arise under additional assumptions. Neither is required by the effective model; neither is presented as a physical explanation. They can be read separately in the [supplements](../supplements/README.md).

**How could someone find evidence against the model?**  
Start by reproducing the equations. For a candidate realization, measure the electrical preparation, material coupling, state dynamics and normalization independently; publish a prediction for the force sign, symmetry null and magnitude before measuring force; then test it using calibrated blinded measurements and appropriate controls. If a scoped prediction fails with adequate measurement resolution, that realization is rejected in its tested domain. A failure to identify or measure needed parameters is inconclusive as to the broader hypothesis.

## How to contribute

The most useful contributions are well-scoped corrections, mathematical counterexamples, candidate interactions and reproducible test results, including null or inconclusive findings.

[Open an issue in this repository](https://github.com/Keyare/Buhler-PT/issues). For an equation correction, identify the document, equation or code version, the stated assumption, and a derivation or reproducible counterexample. For a proposed interaction, identify its degrees of freedom, the relevant material coupling, predicted response and reaction, and parameter measurements that would distinguish it from alternative mechanisms. For a test, provide the preregistered prediction, calibration procedure, controls, raw data or links, uncertainty, and what would reject the claim.

Sharing an idea is not the same as establishing it. The project welcomes explicit tests and reported failures, not just favorable outcomes. Licensing remains undecided; see the repository's [citation and disclosures](../README.md#citation-disclosures-and-access) before redistributing material.

## Continue reading

- [Glossary of the model's terms](glossary.md)
- [Core paper with all assumptions and formulas](theory.md)
- [Verified mathematical derivations](derivations.md)
- [Independent validation roadmap](validation.md)
- [Claim and evidence register](claim-register.md)
- [Missing-field research guide](missing-field.md)
- [Independent literature and source provenance](references.md)
