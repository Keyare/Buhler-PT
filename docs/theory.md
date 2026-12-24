# Buhler-PT3.51-bound-charge-model

**Brad Hammerstron** — Independent researcher

Model PT3.51 · Repository revision 3.52.0 · Original model dated 22 December 2026 · Extended technical manuscript (not peer reviewed)

## 1. Purpose and scope

Consider a solid dielectric with a spatially prepared electrical state. Is it possible for that state to control the momentum exchange between the body and a separately maintained nonequilibrium environment? PT3.51 formulates one specific, falsifiable answer. It is an effective statistical-force hypothesis. Neither a new elementary field nor a particular material implementation has been identified.

The proposal treats the electrical preparation as a **control of interaction**, not necessarily a source of all the mechanical energy. At thermal equilibrium, or when the relevant drive vanishes, the idealized stationary signed force calculated here is zero. For a moving body doing sustained work, an actual energy supply and opposite momentum transfer are necessary. Ordinary electromagnetic forces, thermal effects, forces on supports, and internal stress must be accounted for separately.

### Historical and mathematical starting point

The starting point of PT3.51 was Charles Buhler's proposed equations for an electrically prepared body, including his distinction between free-field and retained-charge contributions. The public primary source is his [29 August 2026 APEC conference presentation, 12:35](https://www.youtube.com/watch?v=H3uQ9DObmZU&t=755s), with the meaning of an injected retained charge clarified at [27:44](https://www.youtube.com/watch?v=H3uQ9DObmZU&t=1664s). His earlier [2 August 2025 public interview, 23:22](https://www.youtube.com/watch?v=VuOx7n77G78&t=1402s) provides the initial third-order interaction motivation. Both are publicly accessible recordings, not GitHub files or peer-reviewed reports.

In the notation used here, the scalar proposal is

$`F_{\mathrm B}=\epsilon_0 A(\alpha E_F+E_B)^2,`$

where $`E_F`$ denotes the applied/free-field contribution, $`E_B`$ the retained field contribution, and $`\alpha`$ is the electromagnetic fine-structure constant. This attribution concerns the proposed equations, not any experimental claims. For fixed retained field, area and calibration, expanding this scalar expression gives $`aE_F^2+bE_F+c`$ with $`a=\epsilon_0 A\alpha^2`$, $`b=2\epsilon_0 A\alpha E_B`$, $`c=\epsilon_0 A E_B^2`$, and hence $`b^2=4ac`$. It is nonnegative and convex in the stated signed field variable; without a separate orientation rule it cannot distinguish mirrored interior charge arrangements.

The third-order proposal also considers mixed powers $`q_1^2q_2`$ and $`q_1q_2^2`$; when they share the same spatial coefficient, their combined charge factor is $`q_1q_2(q_1+q_2)`$. A term depending only on the charges' separation cannot generate a net force on a rigidly translated isolated pair. These observations motivate treating material charge preparation and external momentum exchange explicitly.

PT3.51 is **an independent theoretical extension motivated by these equations**, not a derivation of them, a verification of their physical claims, a collaboration, or a claim of endorsement by Charles Buhler. It replaces the scalar expression with a conditional tensor-valued, driven-medium model whose material law and external carrier are still hypotheses. In particular, it does not derive a fine-structure-constant weighting or identify the carrier. The numerical work in this repository is wholly synthetic and does not fit or use experimental datasets.

### Scientific context

Nonequilibrium statistical forces and their sensitivity to transition-path kinetics are established topics in statistical mechanics [1–3,13]. Space-charge storage and the dependence of electrical relaxation on material conditions have been studied independently [4–6]. These works motivate the mathematical ingredients but do not establish the proposed coupling or any anomalous whole-body force.

![Model and its system boundary](../figures/concept.svg)

## 2. Definitions and units

| Symbol | Meaning | SI units |
|---|---|---|
| $`X`$ | Absolute coordinate of the translated source | m |
| $`z=x-X`$ | Position through source in its moving frame | m |
| $`A`$ | Defined interaction area of a planar model | m² |
| $`d`$ | Dielectric thickness | m |
| $`E,E_{\ast}`$ | Local field and independently chosen reference field | V/m |
| $`\rho_t`$ | Injected, trapped charge density | C/m³ |
| $`\mathbf P_{\rm pol}`$ | Conventional dielectric polarization | C/m² |
| $`\epsilon`$ | Linear permittivity | F/m |
| $`H`$ | Hypothetical dimensionless real symmetric traceless response tensor | 1 |
| $`u,v`$ | Quadratic and cubic invariants of $`H`$ | 1 |
| $`t_i,\chi_i`$ | Layer response tag and coupling coefficient | 1 |
| $`A_0,\ell`$ | Tensor-source amplitude and spatial overlap length | 1, m |
| $`\nu_i`$ | Independently defined weight of physical response site or integrated response element | 1 |
| $`n_s(z)`$ | Response-site weight density in a longitudinal continuum description | m⁻¹ |
| $`\rho_{\rm ext}`$ | Number density of interacting external centers | m⁻³ |
| $`\Theta`$ | Energy scale per center; $`k_BT`$ for the canonical thermal branch | J |
| $`w,b`$ | Dimensionless free-energy difference and activity gate | 1 |
| $`p`$ | Occupation probability of the plus state | 1 |
| $`k_0,k_a^\pm`$ | Rate scale and channel transition rates | s⁻¹ |
| $`G,\beta,\delta`$ | Dimensionless gap, activity and drive coefficients | 1 |
| $`\mathcal F`$ | Normalized signed force $`F/(\rho_{\rm ext}\Theta A)`$ | 1 |
| $`F`$ | Signed longitudinal force on the source (not its bath) | N |

Density times energy has pressure units; $`\rho_{\rm ext}\Theta A`$ has force units. In one-dimensional integration, derivatives with respect to length multiply $`dz`$. The number of centers in a slab element is $`\rho_{\rm ext}A\,dz`$.

**Charge terminology.** In ordinary electrodynamics, bound volume charge is $`-\nabla\cdot\mathbf P_{\rm pol}`$ and surface bound charge is $`\mathbf P_{\rm pol}\cdot\hat{\mathbf n}`$ [7]. Conventional piezoelectric and flexoelectric polarization can also depend on strain and strain gradients [12]; these are established electromechanical effects that require separate modeling and controls. Injected charges immobilized in traps are a different population. This paper treats the latter as explicit $`\rho_t`$ while incorporating ordinary reversible linear polarization in $`\epsilon`$. It does not double count polarization charge or equate a trapped electron with an elementary bound-charge density in all contexts. The title refers to electrical charge retained by, or polarized within, the material.

## 3. Physical postulates and limits

P1. The material produces, or modulates, a local coupling tensor $`H(z)`$ acting on an external population with two internal sectors. No established identity of that population is assumed.

P2. The dimensionless material response has a structural transverse contribution and a charge-sensitive contribution. The latter is initially taken even in calibrated local electric field. The form, coefficients, physical site weights, and range are hypotheses; the material mapping must be derived or independently calibrated.

P3. At each location the external sectors have a free-energy difference $`w(H)`$; they are mixed internally sufficiently rapidly to define that difference. Their inter-sector population is maintained by two labeled transition channels at an independently controllable nonzero affinity.

P4. The external population is not simply a component co-moving with the isolated source. Its opposite momentum and the energy required to maintain its drive have to be identified. In the simplest force calculation the density and energy scale are uniform over the interaction region, endpoints far from the source agree, and the environment reaches stationarity faster than the source traverses its interaction length. This idealization does not imply an infinite physically driven reservoir; Section 10 specifies the finite-volume or background-subtracted accounting needed.

These assumptions describe an open system. They expressly exclude deriving a persistent force on an isolated, complete static electromagnetic assembly from its internal field energy alone.

## 4. Material response and spatial order

Use two orthonormal traceless tensors

```math
D=\frac{\mathrm{diag}(1,-1,0)}{\sqrt2},\quad
P=\frac{\mathrm{diag}(-1,-1,2)}{\sqrt6}.
```

For individual response sites centered at $`z_i`$, let $`R_z(\psi_i)`$ rotate the local transverse axes about the longitudinal axis. Define

```math
D_i=R_z(\psi_i)DR_z(\psi_i)^\mathsf T,\quad
t_i=\chi_i\left(\frac{E_i}{E_{\ast}}\right)^2,\quad
H(z)=A_0\sum_i \nu_i e^{-|z-z_i|/\ell}(D_i+t_iP).
```

### 4.1 Physical site weights and continuum limit

The dimensionless nonnegative weight $`\nu_i`$ denotes a calibrated amount of physical response (for example an independently defined active interface or a calibrated integrated material element), **not** a freely chosen quadrature node or a physical plate counted by default. All existing unit-weight examples in this repository set $`\nu_i=1`$ per distinct mathematical response site. They are unchanged; they do not establish that a physical plate is one such site. When replacing a site by co-located subelements with the same $`D_i,t_i`$, their weights must sum to the original weight. The tensor is then exactly invariant under that bookkeeping operation.

A continuous material-response profile can instead be represented by an independently calibrated longitudinal weight density $`n_s(z')`$ (m⁻¹):

```math
H(z)=A_0\int n_s(z')e^{-|z-z'|/\ell}
\left[D(z')+t(z')P\right]\,dz'.
```

In a numerical partition of a fixed physical volume, use $`\nu_i=\int_{C_i}n_s(z')\,dz'`$ for cell $`C_i`$ and a representative $`D_i,t_i,z_i`$. Refinement then approximates a fixed integral instead of multiplying the source amplitude by the number of cells. A mixed set of discrete interfaces and continuously distributed response may be modeled by adding the corresponding terms. Allowing different relative weights represents a different physical preparation, not a change of computational resolution. The existence and spatial density of the response are hypotheses; a material model must determine them independently.

The exponential is a simple finite-range response kernel. Other measured kernels may be evaluated as separate, preregistered variants. The coefficients $`\chi_i`$ are unknown and not determined by permittivity alone. Each electrical state $`E_i`$ must be reconstructed from the measured charge profile; it cannot generally be inferred from terminal voltage.

The two invariant controls are

```math
u=\tfrac12\mathrm{tr}H^2,\qquad v=\tfrac13\mathrm{tr}H^3=\det H.
```

They describe squared tensor magnitude and distribution of its three eigenvalues. Tensor symmetry implies $`u\geq0`$ and $`27v^2\leq4u^3`$. Consequently an arbitrary loop in $`(u,v)`$ may not correspond to a physically realizable $`H`$; all numerical examples are generated from actual traceless tensors.

If $`a_i=A_0\nu_i e^{-|z-z_i|/\ell}`$, $`Y=\sum_i a_it_i`$ and $`R^2=\left|\sum_i a_i e^{2i\psi_i}\right|^2`$, the invariants have closed forms:

```math
u=(R^2+Y^2)/2,\qquad v=Y(Y^2-3R^2)/(3\sqrt6).
```

For two layers with these weighted amplitudes, $`R^2=a_1^2+a_2^2+2a_1a_2\cos[2(\psi_2-\psi_1)]`$. This makes relative axes relevant while a common rotation is immaterial in this ideal geometry. An actual fixed transverse environment could break that symmetry.

### 4.2 Normalization and parameter identifiability

For fixed relative site weights, tags and kernel, the transformation $`A_0\mapsto cA_0`$ with $`c>0`$ sends $`H\mapsto cH`$, $`u\mapsto c^2u`$ and $`v\mapsto c^3v`$. Under $`G\mapsto G/c^3`$ and $`\beta\mapsto\beta/c^2`$, both $`w`$ and $`\beta u`$ remain unchanged; therefore the rates, stationary population, local relaxation and normalized force are identical. Without an independent calibration fixing the scale of $`H`$ and total response weight, the model determines combinations such as $`GA_0^3`$ and $`\beta A_0^2`$, not the three coefficients separately. Rescaling all $`\nu_i`$ by a common factor and inversely rescaling $`A_0`$ is another normalization freedom. The tag law similarly determines $`\chi_i/E_{\ast}^2`$ unless the reference-field convention is fixed.

Specify one reference material response and a reproducible tensor normalization before calibration; report the reference-field convention, relative weights and identifiable combinations, with uncertainties. The force scale also contains the product $`\rho_{\rm ext}\Theta A`$; force data by themselves cannot separately identify these factors. Independent measurements must support claims about each physical quantity. None should be selected after examining force data.

## 5. Driven two-state kinetics and the force law

Let state $`s=+,-`$ have conditional partition function $`Z_s`$ and free energy $`U_s=-\Theta\ln Z_s`$. Define $`w=\ln(Z_+/Z_-)=(U_--U_+)/\Theta`$. The leading phenomenological model uses $`w=Gv`$. The effective coefficient $`G`$ is not fixed by the theory and must be independently determined.

For channels $`a=\pm1`$ choose

```math
k_a^+=k_0e^{a\beta u+w/2+a\delta},\qquad
k_a^-=k_0e^{a\beta u-w/2-a\delta}.
```

The superscripts designate $`-\to+`$ and $`+\to-`$ transitions. The channel-specific log ratio is $`w+2a\delta`$; the dimensionless cycle affinity is $`4\delta`$. The drive must therefore be physically implemented and its power measured; it cannot be an unexplained parameter.

With $`\dot p=\sum_a[k_a^+(1-p)-k_a^-p]`$, the stationary probability and the relaxation time are

```math
p=\frac{1}{1+e^{-(w+b(u))}},\quad
b(u)=2\mathrm{atanh}[\tanh(\beta u)\tanh\delta],\quad
\tau_p=(\sum_a(k_a^++k_a^-))^{-1}.
```

For a uniform externally maintained population and fixed source profile translated by $`X`$, **assuming that the conditional generalized force is the derivative of sector free energies and that any direct drive-related forces are absent or separately accounted for**, the mean modeled force on the source is

```math
F=-\rho_{\rm ext}\Theta A\int_{-\infty}^{\infty}[\partial_z\ln Z_-+p\,\partial_z w]\,dz.
```

The first term integrates to zero for matched remote endpoints. Hence

```math
\boxed{\mathcal F=-\oint p\,dw}
```

and the leading model becomes $`\mathcal F=-G\oint p\,dv`$. The loop is across space, not a cyclic mechanical work source. This is one modeled contribution to source force; reaction, direct effects of the sustaining drive and reservoir stresses need independent closure. The sign is the force on the source in the declared coordinate; the environment and its sustaining equipment carry the opposite reaction in a complete balance. Boundary, density, gradient, and driving stresses need their own terms if the assumptions are relaxed.

### Why two invariants matter

The state energy and the gate need not change proportionally. The differential circulation is

```math
d(p\,dw)=p(1-p)b'(u)\,du\wedge dw.
```

For $`w=Gv`$ this is $`G p(1-p)b'(u)\,du\wedge dv`$. Nonzero signed area can produce a nonzero statistical force. At equilibrium $`\delta=0`$, or when $`\beta=0`$, $`p`$ is a function of $`w`$ alone and the loop integral vanishes exactly. A retraced path, including a single identical centered response site, also gives zero. A pure uniaxial tensor whose profile retraces its curve cannot supply the required independent loop.

Mirroring the entire material profile reverses the spatial traversal and flips the sign. Reversing every local $`E_i`$ in place leaves the tags unchanged, which is **not** the same operation as reversing terminal voltage in the presence of retained charge. Rotation of an in-plane material axis by 180° leaves its dyad unchanged. These are different experimental controls.

For the chosen rates, the stationary cycle current in channel + is

```math
J_+=-J_-=\frac{2k_0^2\sinh(2\delta)}{\sum_a(k_a^++k_a^-)},\qquad \dot Q_{\rm diss}/\mathrm{center}=4\Theta\delta J_+\geq0.
```

The latter interpretation uses local detailed balance and a thermal energy scale and applies to the stationary population only. Section 7 gives the corresponding finite-rate entropy-production expression. It is a cost of the hypothetical driven process, not an estimate of terminal electrical power. Rate normalization, active volume, and physical energy supply must be measured. A positive rate sum guarantees local population relaxation, not global reservoir stability. For the driven branch, the rate cycle remains active at zero local material response; the uniform infinite-volume idealization therefore cannot simultaneously be used as a finite total power model (Section 10).

## 6. Trapped-charge depth, voltage, and retention

For a planar film of thickness $`d`$ and uniform $`\epsilon`$, take the voltage drop left to right as $`V=\int_0^d E(z)\,dz`$. Define

```math
x=V/(dE_{\ast}),\quad S=\frac{1}{\epsilon E_{\ast}}\int_0^d\rho_t(z)dz,\quad M=\frac{1}{\epsilon E_{\ast}}\int_0^d(z/d-1/2)\rho_t(z)dz.
```

Gauss's law gives $`E_R/E_{\ast}=x+M+S/2`$ and $`E_L/E_{\ast}=x+M-S/2`$. The fixed total charge and centered first moment determine both boundary fields, not the interior. With a charge sheet at fractional depth $`f`$, $`M=(f-1/2)S`$. A sheet's distance from an electrode is distinct from its trap binding energy.

### 6.1 Two-site approximation

Take equal parallel material axes, unit site weights, equal $`\chi`$, two response sites separated by $`s`$, $`q=e^{-s/\ell}`$, $`y=x+M`$, $`D_q=1+10q+q^2`$, $`B=1/2+(1-q)^2/D_q`$, and

```math
K=\frac{4G\beta\tanh\delta\,A_0^5 q(1-q)D_q\chi}{15\sqrt6}.
```

The leading weak-amplitude expression derived in [the mathematical appendix](derivations.md) is

```math
\mathcal F\simeq K S y[1-3\chi^2(y^4+B S^2 y^2+S^4/16)].
```

Consequently,

```math
\frac{d^2\mathcal F}{dx^2}\simeq-6KS\chi^2 y(10y^2+3BS^2).
```

For $`KS>0`$ and $`y>0`$ the curvature is negative although the slope may remain positive. This is a prediction of the stated fixed-profile, weak-amplitude approximation, not an all-field universal response. Once its truncated polynomial becomes inaccurate, use the full integral. The full stationary symmetric two-face model is odd about $`x=-M`$, giving a zero at the independently measured symmetry bias.

If the profile stays unchanged, the three signed readings at applied biases $`+x,0,-x`$ obey an additional conditional test. Let $`R=F_0/F_+`$ and $`R_{\rm rev}=F_-/F_+`$, with a calibrated zero, positive forward force, $`M>0`$, $`KS>0`$, and the polynomial branch still rising at $`M+x`$:

```math
4R-3\leq R_{\rm rev}\leq2R-1.
```

For example, a hypothetical measured retention fraction of 0.90 would require a reversed fraction between 0.60 and 0.80 in the same direction under these premises. This is not an empirical claim. Without corrected zero use the offset-independent difference form in the appendix. If the charge moves between readings, or the generalized interior model applies, the bound need not hold.

### 6.2 Interior response and a matched electrical control

Divide the film into five equal intervals; put four idealized trapped-charge sheets at the boundaries. The following is an exact synthetic construction, not a fabrication instruction. Sheet values and field values are in consistent arbitrary units with the field jump proportional to the sheet magnitude.

| Profile | Sheet jumps | Five internal field values | Leading normalized force at zero bias |
|---|---|---|---:|
| A | 2, 0, 3, 1 | −3, −1, −1, 2, 3 | +2.01432 × 10⁻⁵ |
| B | 1, 3, 0, 2 | −3, −2, 1, 1, 3 | −2.01432 × 10⁻⁵ |
| C | 3−√3, √3, √3, 3−√3 | −3, −√3, 0, √3, 3 | 0 |

All fields sum to zero and their squares sum to 24; all sheet sets sum to 6 and have zero centered first moment. Endpoints and therefore electrode charges are equal; the electric-field energy for the ideal uniform dielectric is equal. Normalize field by $`\sqrt{24/5}`$, use five distinct unit-weight response sites spaced by $`\ell`$, and choose illustrative $`A_0=0.25`$, $`\chi_i=0.2`$, $`G=\beta=\delta=1`$. Neither the parameters nor the force are empirical.

![Matched synthetic field profiles](../figures/profiles.svg)

The full cubic response separates A and B even though the two-face approximation gives zero for all three at zero bias.

![Full conditional force curves versus applied bias](../figures/bias.svg)

The result concerns internal spatial order, not a force difference between ordinary isolated planar capacitors (whose whole-system electrostatic force is zero in the ideal shielded limit). A real comparison must match exterior stresses and readout conditions.

The [separate Stark calculation](../supplements/stark/README.md) uses these same three profiles to test a different transport law. Its sign for A differs from the example above.

### 6.3 Supply removal is not zero internal field

Disconnecting a supply can isolate charged electrodes at a nonzero floating voltage. A verified clamp at zero applied voltage is different. With fixed electrode charges and exterior fields, redistribution of trapped charge can alter the terminal voltage without changing the two face fields; with a clamp, electrode charges can change.

With common exponential decay of all trapped charge, $`\rho_t(z,t)=\rho_t(z,0)e^{-t/\tau_q}`$, at clamped zero bias the internal field scales the same way. At weak electrical response a signed profile force with a nonvanishing linear-in-tag term scales as $`e^{-2t/\tau_q}`$. This assumes maintained affinity, identical decay shape, and a nearly constant structural/environmental response. If the only source of $`\delta`$ is the removed drive, retained charge alone is insufficient to maintain a stationary force. Finite-rate transients can differ.

![Conditional charge-retention decay](../figures/retention.svg)

## 7. Relative axes, spacing, charge ratio, and finite-frequency control

For two unevenly prepared unit-weight sites at $`z=\pm\ell/2`$, take $`t=(0.25,0.75)`$ and the same illustrative amplitude and gate parameters. Holding preparation fixed while rotating one transverse axis gives:

| Relative angle | $`\mathcal F\times10^6`$, cubic model |
|---:|---:|
| 0° | +5.30281 |
| 30° | +0.79302 |
| 45° | −1.12721 |
| 60° | −0.45268 |
| 90° | +2.81970 |

![Conditional relative-axis response](../figures/orientation.svg)

These example signs depend on coupling, overlap, and preparation. The invariance under common rotation (if environment isotropic), reversal of the relative angle, and rotation of either axis by 180° are stronger structural predictions. Exchange the two electrical weights with matched site geometry to test the mirror sign. A single stripe axis is head-tail symmetric and does not itself define forward thrust. Changing spacing can change overlap and may change the sign; it is not a universal monotonic amplifier.

For two independently addressed identical cells with fixed total field energy and positive charge-magnitude ratio $`r=|q_2/q_1|\geq1`$, their tag difference scales as $`(r^2-1)/(r^2+1)`$ at weak response when the field-to-charge relation is common and linear. This approaches unity, so multiplying a tiny starting response can have a large ratio but cannot establish an arbitrarily large absolute force. Coherent cross-layer terms can prevent strict additivity; use the full weighted tensor superposition and measure interaction range. Changing physical site weights is distinct from refining the spatial quadrature. When many sites overlap, $`u`$ and $`v`$ can be large even if each site is weak. The cubic gap $`w=Gv`$ can be treated as a declared phenomenological gap throughout a numerical sweep, but its physical accuracy at large total response is not controlled by the weak-amplitude expansion. Quantify the realized invariant range and distinguish sensitivity to higher-order gap functions, weight uncertainty and saturation. No power or efficiency gain is established.

### Finite-frequency proposal

An even-in-field local response to $`E_i=E_{i,0}+E_{i,\omega}\cos(\omega t+\phi_i)`$ contains DC and second harmonic terms; the first harmonic is present if $`E_{i,0}\ne0`$. For two identical sites with equal tag offsets and amplitudes, $`t_i=t_0+a\cos(\omega t+\phi_i)`$, a time reflection around the negative mean phase exchanges the tags. The instantaneous quasistatic force flips under exchange, so its cycle average is zero for **any** phase lag. More generally this all-phase null holds for identical waveforms that are even under a common choice of time origin, including the square of a DC-shifted cosine, or when the joint distribution of the two tags over a cycle is invariant under exchange. Identical arbitrary time-asymmetric waveforms shifted in phase need not have that property; even in the quasistatic limit they can produce a nonzero mean. See [Derivations `5](derivations.md#phase-reflection). For the reflection-symmetric waveform and geometry above, a nonzero mean requires additional broken symmetry, an external drive effect, or finite-rate dynamics; phase lag alone does not guarantee it.

Beyond the stationary limit integrate $`\dot p=\sum_a[k_a^+(1-p)-k_a^-p]`$ at each position using measured rates, drive phase and preparation. A moving source at velocity $`U`$ can require a convective/advection term for local population evolution. The usual $`|U|\tau_p/\ell\ll1`$ criterion is a heuristic when the important spatial variations occur on the scale $`\ell`$; rapid changes in the nonlinear local target population or faster harmonics can require much slower motion or excitation.

For the stated local Markov equation, let $`p_{\ast}`$ be the instantaneous stationary target, $`\kappa=\sum_a(k_a^++k_a^-)`$, $`e=p-p_{\ast}`$, and let the derivative follow the relevant local environment when transport is specified. Then

```math
\frac{de}{dt}=-\kappa e-\frac{dp_{\ast}}{dt}.
```

An integrating factor gives, if $`\kappa\geq0`$ with strictly positive rate scale,

```math
|e(t)|\leq |e(t_0)|e^{-\int_{t_0}^t\kappa(s)\,ds}
+\sup_{t_0\leq s\leq t}\frac{|\dot p_{\ast}(s)|}{\kappa(s)}
\left(1-e^{-\int_{t_0}^t\kappa(s)\,ds}\right).
```

Check both decay of the initial transient and the dimensionless local lag against the required prediction tolerance. For a static profile moving past a fixed center, the target derivative includes $`-U\partial_z p_{\ast}`$; if modulated it also contains explicit time variation. Under the same force normalization and matched endpoints, the error in instantaneous normalized force relative to the quasistatic value is bounded by $`\sup_z|e(z,t)|\int |\partial_z w|\,dz`$. Fast intrasection equilibration is still a separate premise. Finite-rate momentum, transport, and dissipation must be separately modeled rather than assuming the static formula predicts performance at speed.

**Nonstationary entropy production.** The actual instantaneous channel currents are $`J_a(t)=k_a^+(1-p)-k_a^-p`$ and satisfy $`\dot p=J_++J_-`$. For strictly positive rates and $`0<p<1`$, the dimensionless entropy-production rate of this two-state Markov model is

```math
\sigma(t)=\sum_a J_a(t)\ln\!\left(\frac{k_a^+(1-p)}{k_a^-p}\right)\geq0.
```

Each current times its own log ratio is nonnegative by the monotonicity of the logarithm. If $`s_{\rm pop}=-p\ln p-(1-p)\ln(1-p)`$ is the dimensionless population entropy, the same expression is

```math
\sigma=\frac{ds_{\rm pop}}{dt}+\sum_aJ_a(w+2a\delta).
```

In the common-temperature thermal branch the physical entropy-production rate of this Markov model is $`k_B\sigma`$. At stationarity $`\dot p=0`$, it reduces to $`4\delta J_+`$ and the dissipated power per center is $`\Theta\sigma=4\Theta\delta J_+`$ as stated in Section 5. Under periodic modulation $`p`$ generally differs from $`p_{\ast}`$, the population entropy can vary, and modulation can do work. Even when $`\delta=0`$, a time-dependent drive need not be at equilibrium. The stationary power formula and bound in Section 10.1 do not apply to nonstationary populations; use actual currents and a candidate-specific energy and heat balance rather than treating $`\Theta\sigma`$ as the instantaneous heat or total RF input power. In a periodic state the population entropy returns to its original value over a cycle.

## 8. Supplementary mathematical derivations

Separate [mathematical supplements](../supplements/README.md) preserve two illustrative derivations of cubic invariant responses under additional assumptions. Their assumptions and coefficients are not postulates of PT3.51. The main theory's leading effective gap is $`w=Gv`$ with $`G`$ to be independently established.

## 9. Independence of the effective model

The physical identification of the interaction and the effective coefficient $`G`$ remain open. Neither of the optional mathematical constructions in the [supplements](../supplements/README.md) supplies an established value of $`G`$, material coupling, drive, or physical carrier for this model.

## 10. Absolute magnitude and physical closure

The force prediction is in newtons only after independent values of $`\rho_{\rm ext},\Theta,A,H,w,b`$ and the actual environmental boundary conditions are known. Standard SI constants, including the fine-structure constant, may be taken from NIST/CODATA [14]; the model does not assign the electromagnetic fine-structure constant to any unknown coupling parameter. The effective active area is not necessarily the geometric area of each layer and must be defined before prediction. In the simple example that gives $`\mathcal F=2.01432\times10^{-5}`$, an explicitly hypothetical pressure scale of 1000 Pa and area of 0.01 m² would give $`F\approx0.0002014`$ N; neither pressure nor coupling is asserted to be available. Inverting a force measurement to obtain that scale and then calling it a prediction is circular.

### 10.1 Finite interaction region and background power

The infinite-line integral is a localized force idealization. It must not be interpreted as an assertion that an infinite bath can be driven at finite power. In the thermal branch, at $`H=0`$ one has $`u=w=0`$, the summed rate is $`4k_0\cosh\delta`$, and the stated current reduces to $`J_+^{(0)}=k_0\sinh\delta`$. Thus the background dissipation per center is

```math
q_0=4\Theta\delta k_0\sinh\delta.
```

For nonzero drive this is positive, even far from the source. For the **stationary** rate law with fixed $`k_0,\delta,\Theta`$, write $`\xi=\beta u`$ and denote the summed rate by $`\kappa`$. Since

```math
\begin{aligned}
\kappa&=2k_0\left[e^{w/2}\cosh(\xi+\delta)
+e^{-w/2}\cosh(\xi-\delta)\right]\\
&\geq4k_0\sqrt{\cosh(\xi+\delta)\cosh(\xi-\delta)}\\
&=4k_0\sqrt{\cosh^2\delta+\sinh^2\xi}
\geq4k_0\cosh\delta,
\end{aligned}
```

the arithmetic-geometric mean inequality gives a bound on the thermal dissipated power per center:

```math
0\leq q(H)=\frac{8\Theta\delta k_0^2\sinh(2\delta)}{\kappa}
\leq q_0=4\Theta\delta k_0\sinh\delta.
```

For $`\delta\ne0`$ equality requires both $`\xi=0`$ and $`w=0`$; when $`\delta=0`$ the stationary powers vanish. This bound is a consequence of the chosen symmetric rate prefactors and fixed parameters, not a universal bound on other mechanisms or time-dependent response. Other rate laws must be derived and tested separately. Integrating over an infinite uniform driven bath would give divergent total dissipation, despite the finite localized force integral. A proposed realization must instead specify the finite active driven region, reservoir/support geometry, and boundary terms; its total instantaneous or cycle-averaged power includes the full driven volume and any replenishment. Alternatively, a **reference-subtracted local calculation** may quantify excess dissipation over the same driven environment with no source. In a finite reference volume $`V_d`$ with uniform $`\rho_{\rm ext}`$,

```math
\Delta\dot Q(V_d)=\int_{V_d}\rho_{\rm ext}\left[q(H)-q_0\right]\,d^3x\leq0,
\qquad q(H)=4\Theta\delta J_+(H).
```

For the stated exponentially localized source and fixed finite coefficients the excess integrand decays as the material response vanishes. This excess is nonpositive for the specified stationary branch with the same background parameters. Its units are watts (an energy difference would require integration over time). A negative excess is a reduction of modeled stationary dissipation relative to the no-source reference, not a source of available work; absolute drive power remains nonnegative and the sustaining drive and reference state still require a physical budget. The bound does not cover changed reference parameters, other rate laws or driven time-dependent populations. A candidate with different dynamics must derive its own dissipation and reference state.

For a nonuniform but prescribed external population and energy scale, the same conditional sector-force ansatz at fixed environment would have a spatial weight $`\rho_{\rm ext}(z)\Theta(z)A`$ inside the integral; in general the baseline term $`\partial_z\ln Z_-`$ then does not cancel. Finite boundaries may also prevent a closed profile and exact nulls. Keep all applicable endpoint and weight terms rather than carrying over the uniform closed-loop formula. In a physically finite approximately uniform bath, verify that the material response is negligible near the boundaries and quantify truncation. Additional source-dependent environmental response or forces from the drive require their own derivation.

### 10.2 Physical dynamical closure

For finite regions, interaction-time, population transport, density response, and source motion, add an independently justified transport law. For a complete control volume,

```math
\frac{d}{dt}(\mathbf P_{\rm device}+\mathbf P_{\rm environment}+\mathbf P_{\rm field})=-\oint\boldsymbol\Pi_{\rm out}\cdot d\mathbf S+\mathbf F_{\rm external}.
```

Here $`\boldsymbol\Pi_{\rm out}`$ is the outward momentum-flux tensor, and the external term includes supports and supplied fields not inside the control volume. Use a consistent stress convention. When everything is enclosed with no flux or external force, total momentum is constant. In conventional electrodynamics the Maxwell stress surface integral and field-momentum derivative provide a concrete check [9]. Internal electrostatic tractions cancel across a complete static planar assembly with no exterior stress difference.

A body moving with speed $`U`$ along its force delivers $`FU`$ mechanical power. At steady conditions the physical drive must pay the work plus all losses; transient storage must be included in the full energy balance. A nonzero static force reading at zero displacement is not a measurement of mechanical work or net power output.

The mathematical model does not name the external carrier or give a constitutive law for its stress, propagation, coupling, or replenishment. It is therefore deliberately incomplete as a physical theory. Identifying and independently calibrating a carrier and checking its causal, momentum-conserving dynamics is the central test, not a detail that can be supplied by parameter fitting.

## 10a. The missing field or force: active research objective

**We are still looking for the hidden field or force that will complete this theory.** PT3.51 currently predicts conditional interaction behavior but leaves the physical carrier and its dynamical field equations unresolved. For actionable, mechanism-neutral screening questions and submission criteria see the [missing-field research guide](missing-field.md). The following properties describe the interaction for which a physical explanation is sought.

### Target effective properties of a viable physical completion

These properties specify the effective behavior of PT3.51 and its conditions of validity. A physical completion should derive the response or identify and test departures from it.

- **External momentum exchange.** The carrier must be able to exchange directed linear momentum with the electrically prepared body and transmit the opposing momentum to a physically identifiable receiver, stress or outgoing flux. A field entirely confined to and co-moving with an isolated assembly cannot supply sustained net whole-body thrust. Identify the interaction stress and reaction path.

- **Coupling to retained electrical states.** It must respond to spatially distributed polarization-bound charge and/or injected trapped charge through a physical, material-dependent coupling operator. The actual mechanisms for these distinct charge populations must be resolved; a dependence on terminal voltage, net charge or stored energy alone is insufficient. In the present constitutive ansatz the calibrated local tag is $`t_i=\chi_i(E_i/E_{\ast})^2`$: a candidate must derive or independently verify this even-in-field dependence and the separate response to retained versus applied field.

- **Effective tensor response and two independent invariants.** The interaction must admit an effective symmetric traceless rank-two material-response tensor $`H`$ with independent invariants $`u=\mathrm{tr}(H^2)/2`$ and $`v=\mathrm{tr}(H^3)/3`$. It must retain information about relative material axes, eigenvalues and spatial order. The carrier itself need not be a fundamental tensor field: a scalar, vector, collective excitation, or multicomponent field is admissible if its derived effective coupling has the required structure.

- **Internal states and complementary transition pathways.** The candidate must provide at least two distinguishable effective sectors with conditional partition functions or an equivalent coarse-grained state variable, and at least two distinguishable transition channels with forward and reverse processes (or a demonstrably equivalent nonequilibrium mechanism). For the specified realization all four rates must be positive and measurable, with effective channel log-ratio $`w+2a\delta`$ and cycle affinity $`4\delta`$. Two separate fundamental fields are not required.

- **Independent energy-gap and kinetic responses.** The sector free-energy contrast must depend on the charge-sensitive tensor through $`w\simeq Gv`$ in the leading branch, while the relative channel activity must depend independently on $`u`$ through $`b(u)=2\mathrm{atanh}[\tanh(\beta u)\tanh\delta]`$. A candidate in which both responses reduce to one retraced scalar state variable cannot produce the proposed stationary circulation. Measure the gap and kinetic gate separately (see [1–3,13]).

- **Nonequilibrium activity and energy supply.** A sustained nonequilibrium affinity $`\delta\ne0`$ and nonzero gate response $`\beta`$ must be physically realizable and maintained against dissipation. Identify the drive, its source, replenishment, losses and entropy production, including the finite active region and background power rather than interpreting the infinite-line force integral as a power budget. At equilibrium or when the gate is insensitive, the model predicts zero stationary loop force. Retained charge may control coupling but is not automatically a sustained energy source.

- **Spatial overlap and distinguishable internal charge order.** The interaction must have a measurable spatial response kernel and overlap length $`\ell`$ sufficient to distinguish the spatially ordered regions of the source and generate a non-retracing path in $`(u,w)`$. Derive the range, attenuation, coherence or correlation properties as applicable; the exponential kernel is an ansatz, not a requirement of every completion. Specify physical site weights or a normalized continuum response density so that rediscretizing an unchanged material does not alter its predicted coupling. The interaction must not average away the asymmetry responsible for the signed loop.

- **Directionality and symmetry.** The signed force must arise from the orientation/order of the prepared system relative to the coupled environment, not merely an unsigned electric pressure. It must reproduce the sign reversal on full spatial mirroring and the exact retraced-profile, equilibrium and gate-off nulls in the stated matched-boundary limit; common-axis rotation and head-tail axis symmetries apply when the environment respects the assumed isotropy. A fixed external directional background is not required, but any such background must be modeled.

- **Charge-history and frequency response.** The coupling and state populations must respond consistently to measured charge retention, depth redistribution, applied field and independently measured relaxation rates. The quasistatic regime requires fast intra-sector relaxation and small local target-population lag at the required prediction tolerance; $`|U|\tau_p/\ell\ll1`$ is a scale estimate only when significant spatial variations occur on the range scale. Outside it, derive causal time-dependent, transport and, if electrically modulated, RF response including harmonics, delays, bandwidth and dissipation. RF enhancement is not a requirement or a demonstrated result.

- **Physical accessibility and environmental dependence.** The carrier must be present, excitable, or able to mediate a coupling wherever the physical realization claims to operate. Predict how density, temperature, pressure, shielding, surrounding matter and boundaries affect the coupling and reaction. If operation in vacuum is proposed, the candidate must explain coupling and momentum transfer without relying on a residual-gas or ordinary discharge force. Universal abundance, infinite range and immunity to shielding are not assumed.

- **Adequate independently calibrated force scale.** The candidate must predict the absolute force in SI units, rather than fitting an overall constant to the target force. Derive or measure the density of interacting centers $`\rho_{\rm ext}`$, energy scale $`\Theta`$, active area $`A`$, coupling, rates and spatial profile; $`F=-\rho_{\rm ext}\Theta A\oint p\,dw`$. The available momentum flux and energy budget must be sufficient for the claimed magnitude at the claimed speed and geometry. No minimum magnitude is currently established by this theory.

- **Mathematically and physically self-consistent dynamics.** For a developed candidate, define its governing laws, interaction and source terms, applicable boundary/initial conditions, regime of validity, and energy and momentum exchange. The present PT3.51 open-system balance is the effective target; a proposed generalization must explicitly derive its accounting, identify the effective reaction or equivalent momentum transport, and offer testable consequences.

- **Independent testability.** Derive the effective interaction and state response, or identify and retest departures in a proposed variant. Give measurable parameters, distinctive predictions, experimental discriminators, and quantitative rejection criteria.

**Screening logic.** The core mathematical reason for the requirements is $`d(p\,dw)=p(1-p)b'(u)\,du\wedge dw`$. With the assumptions of Section 5, a nonzero signed loop force requires a nonzero drive/gate response and a non-cancelling weighted circulation. A carrier whose calibrated gap and gate depend on the same single retraced scalar, or whose coupling has no net directional spatial circulation, does not realize this particular effective mechanism without revision, regardless of its energy capacity. Independent literature on driven media [1–3,13] provides a basis for considering such statistical forces but does not identify the carrier. A candidate need not have a large unobserved reservoir, an elementary tensor field, a particular particle mass, a fixed preferred frame, or a predetermined enhancement factor. These are open physical questions, not deductions.

**Validation standard.** Begin by identifying the candidate's dynamical and coupling operators; then measure the charge profile, response tensor, energy gap, four rates (or equivalent response), pressure scale and spatial kernel without fitting a force. Freeze predictions for signed force, nulls, symmetry, speed, environment and magnitude; test them with the [validation manual](validation.md), including complete energy/momentum accounting. Absence of a detected carrier is not evidence of a hidden one; a positive force reading alone would not establish its identity.

## 11. Alternative ordinary near-field discriminator

Ordinary nonreciprocal electromagnetic media at different temperatures can exchange momentum with separately supported objects in theory [10]. That is an example of a specific known field and its reaction, not a demonstration of PT3.51. A separately defined passive, near-equilibrium, same-mode comparator in [the appendix](derivations.md#8-separate-near-field-comparator) supplies a thermal-force capacity bound and an ideal layer-order null. It should be treated as a competing or calibration mechanism until the PT coupling is independently established. Do not identify heat transfer, optical directional contrast, or a local torque with an independently measured net linear force.

## 12. Discussion and conclusion: conditions for validation

### What is assumed, what follows, and what remains untested

| Status | Examples |
|---|---|
| Constitutive and dynamical assumptions | Material tensor and physical weights, spatial kernel, quadratic field tag, gap law, two-channel rates, generalized sector-force derivative, external population and regime of stationarity |
| Mathematical consequences in the specified domain | Invariant identities and admissible region, stationary population, affinity, geometric force and symmetry/null identities, weak-amplitude expressions and conditional bounds, independence from arbitrary site subdivision at fixed weights |
| Numerical illustrations | Synthetic charge profiles, relative-axis calculations, response curves, and native verification; these test the mathematics but not a physical carrier |
| Open physical and empirical questions | Nature of the interaction, measurement of the tensor/site weights and gate, valid gap and kernel over the intended range, absolute scale, drive and background power, response/transport, external reaction and controlled tests |

The [independent matrix and spatial-weight check](../scripts/verify_model_structure.py) supplies an alternative numerical test of the tensor and normalization identities. It does not establish the constitutive assumptions.

The theory supplies a precise set of conditional predictions: loop-area dependence, equilibrium and mirror nulls, electrical state sensitivity beyond endpoint fields, and relative-axis and overlap dependence. It allows a single carrier with multiple internal states or nonlocal responses; multiple distinct fields are not a requirement.

The proposed interaction is not established solely by mathematical consistency, by a force fit, or by analogy with independently studied driven media. A successful physical realization must pass the staged [validation manual](validation.md), including carrier identification, spectroscopy and population kinetics, independent electrical-state and SI calibration, blinded force comparisons, conventional control modeling, and complete energy/momentum closure. Failure of a specific independently proposed realization does not establish any other realization.

### Declarations and reproducibility

**Author:** Brad Hammerstron (independent researcher). **Funding:** no external funding. **Competing interests:** none declared. **Ethics:** this is mathematical and computational research; no human or animal participants were studied. **AI assistance:** ChatGPT assisted literature retrieval, mathematical development, numerical implementation, and drafting; the author should independently check the complete work before submission. **Data and code availability:** all generated data, parameters, original figure sources, and simulation code are available in this public repository. No historical or experimental dataset was used. **License:** undecided; no reuse license is granted by this draft. **Status:** not submitted to a journal or preprint server; no DOI or arXiv identifier is claimed.

Reference numbers refer to the [full bibliography](references.md), including the primary public recordings for the historical starting point [15,16]. The [reproduction program](../reproduce.py) evaluates all illustrative data using explicit inputs.
