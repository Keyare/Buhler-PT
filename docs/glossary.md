# Glossary

[Start here](start-here.md) · [Repository home](../README.md) · [Full definitions and units](theory.md#2-definitions-and-units)

These explanations distinguish familiar scientific quantities from the **hypothesized** PT3.51 quantities. A mathematical definition does not establish a physical realization.

| Term | What it means here |
|---|---|
| Dielectric | Material that can be electrically polarized; many dielectrics can also contain immobilized charge. |
| Polarization | Separation or alignment of positive and negative charge contributions within a material. Its spatial variation and boundaries determine conventional bound charge. |
| Bound charge | In standard electrodynamics, charge associated with polarization, rather than freely moving charge. This is distinct from injected charge immobilized in traps. The title uses retained electrical state broadly; the theory tracks the specific populations explicitly. |
| Trapped (retained) charge | Charge that remains immobilized at sites or interfaces over a relevant observation time. Its position and lifetime can be measured independently of a claimed force. |
| Applied electric field / bias | Field contribution from the externally controlled electrical condition; zero applied bias need not mean zero field within a material containing retained charge. |
| Charge distribution / order | The signed charge pattern and spatial ordering within the material, not merely its total charge. |
| Depth profile | A position-resolved measurement or model of how an electrical quantity changes through a specimen. |
| Permittivity | A material's electrical response to electric fields; its magnitude and loss can depend on frequency, direction and other conditions. |
| Anisotropy / material axis | Dependence of a material response on direction, often represented by preferred axes. |
| Response site | A mathematical element in the model at a chosen position. A site is not necessarily a physical plate, electrode, dielectric interface or independently established coupling element. |
| Response-site weight | The modeled amount of physical coupling associated with a mathematical site. If an unchanged specimen is represented with smaller computational pieces, their weights must sum consistently; subdividing alone must not create a larger specimen or new source strength. |
| Continuum representation | A limit in which weighted response sites represent an extended distribution. Mathematical resolution changes the description, not the physical quantity of material. |
| Charge-sensitive response tag | A dimensionless modeled weight for a response site, constructed as a material coefficient times squared local field relative to a chosen reference. A measured coupling law remains to be established. |
| Tensor (H) | A mathematical array describing a direction-dependent response. PT3.51 postulates a symmetric traceless three-dimensional tensor; the underlying interaction need not itself be a fundamental tensor field. |
| Invariant (u, v) | A number calculated from a tensor that does not change under common rotation of its coordinate description. PT3.51 uses two different invariants to encode response magnitude and eigenvalue structure. |
| External carrier / hidden field | The unresolved physical degrees of freedom that would interact with the material and transfer momentum. No carrier has been identified. |
| Coupling | The hypothesized relationship between the material's electrical state and the external interaction. |
| Nonequilibrium / driven environment | A system maintained away from its equilibrium state by an ongoing source of activity or energy. The stationary model responds to an independently maintained drive; the RF extension additionally considers periodic electrical modulation. |
| Sector / transition channel | An effective state category and a possible pathway for moving between states. The model assumes two sectors and two complementary channels. Their physical identities must be established for a candidate interaction. |
| Population / occupation probability | Fraction or probability of being in one of the modeled states. |
| Free-energy gap | The difference between conditional state free energies; the model expresses it in dimensionless form using an energy scale. |
| Relaxation time | Characteristic time for the modeled state population to approach its stationary value after a small perturbation under fixed conditions. |
| Quasistatic | Changing conditions slowly enough that internal states can closely follow their instantaneous stationary response. |
| Interaction range (ℓ) | The characteristic distance of the assumed spatial overlap kernel. Its numerical value in physical units is unknown. ℓ is not a plate thickness or measured gap. |
| Spacing / span | Distance between the centers of mathematical sites, or the distance between the first and last sites. Actual surface clearance additionally requires a physical geometry and thickness. |
| Collective overlap | Several modeled site contributions overlap at common spatial locations. Their sum enters nonlinear response calculations, whose force may reinforce or cancel rather than simply add. |
| Charge ratio | Ratio of charge magnitudes. In the geometry/RF models the corresponding field/tag ratio is conditional on a verified common charge-to-field mapping. |
| Fixed per-pair / fixed total tag proxy | Two numerical comparison conventions. Per-pair allows its total tag sum to rise when pairs are added; fixed-total keeps that sum constant. Neither by itself controls total physical material, stored energy or electrical drive power. |
| Fixed span / fixed material weight | Separate comparisons that hold modeled extent or total structural response weighting fixed as sites are changed. They help distinguish adding material from rearranging the same amount of modeled response. |
| Energy proxy | A model quantity, such as a sum of squared local fields, used for comparisons. It is not independently measured total stored energy, electrical power or efficiency. |
| Force / thrust | Directional mechanical force. The SI unit is the newton (N); one newton equals one thousand millinewtons (mN). Net thrust requires testing the whole system, not an internal component force. |
| Signed force | Force resolved along a declared axis: positive and negative indicate opposite directions. |
| Normalized force | Dimensionless force divided by the unknown model force scale. It cannot be converted to newtons without independent calibration. |
| Force multiple | Ratio of a calculated response to a clearly defined, nonzero reference response. A large ratio may reflect a very small denominator; it is not an absolute force or efficiency. |
| Parameter identifiability | Whether independent measurements can determine a physical parameter, rather than only a combined product of several unknown coefficients. A fitted force cannot uniquely determine all the unknown scales. |
| Driven-background dissipation | Energy supplied and lost to maintain the model's stationary driven population even without the specimen response. Its finite active region and background must be accounted for separately. |
| Symmetry null | A zero response predicted when an explicitly specified symmetry or matching condition holds. A measurement tests it using a defined uncertainty margin. |
| Radio frequency (RF) | Alternating electrical excitation. The present RF model studies periodic local response and normalized frequency, not an independently identified physical operating band. |
| Amplitude / frequency / phase | Size of a periodic variation, how often it repeats, and relative timing between waveforms, respectively. Phase can matter even when two waveforms have identical average values. |
| Exchange-symmetric joint waveform distribution | Over a full cycle the two local response waveforms visit paired states with the same weights as when their labels are exchanged. This symmetry—not simply having equal means—allows an ideal quasistatic phase response to cancel. |
| Rectification | A nonlinear response to an oscillating input that gives a change in average output. This can occur without any general promise of enhancement. |
| Verification | Checking that a calculation implements its specified mathematical assumptions accurately. |
| Validation | Testing whether a model's predictions describe measurements of a real system under the specified conditions. |
| Falsification / rejection criterion | A predefined observation that conflicts with a specific model prediction at adequate resolution, within its verified domain. |
| Uncertainty | Quantified limits on prediction, calibration or measurement; not merely the displayed resolution of an instrument. |

The exact symbol definitions, assumptions, and SI-unit conventions are in [the technical theory](theory.md#2-definitions-and-units).
