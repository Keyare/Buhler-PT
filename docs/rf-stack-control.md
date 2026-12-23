# Radio-frequency control of PT3.51 plate stacks

**Supplementary research proposal · Brad Hammerstron, independent researcher · 22 December 2026**

[Main preprint](../pdfs/Buhler-PT3.51-main.pdf) · [Effective theory](theory.md) · [Geometry study](geometry-exploration.md) · [Numerical report](../results/rf-control.json) · [Reproduction code](../scripts/reproduce_rf.mjs)

## In plain language

- RF may change the **timing** and size of a layer's electrical response. Under the assumed finite-rate population dynamics, phase changes can reinforce the signed mean force, cancel it or reverse it.
- It is not a universal amplifier. The original 1.870× result is for a moderately imbalanced 1.5:1 preparation, and an already strongly imbalanced static example has a larger normalized force.
- The model does not establish a physical operating frequency, absolute force, electrical efficiency, or an actual RF-controlled interaction. The unknown field and its response rate still have to be measured.

## Abstract

Radio-frequency (RF) electrical excitation gives a potential additional means of controlling the spatial charge-dependent response of the PT3.51 stack. This supplement derives the quadratic mixing of local electric fields, the phase-sensitive response of a finite-rate two-sector population, and a conditional time-averaged force. Independently commanded alternating layer groups may change mean force, suppress it, or reverse its direction without mechanically changing the stack. In an illustrative 24-response-site geometry, a moderate mean field-magnitude proxy ratio of 1.5:1 yields a 1.870-fold normalized force at one sampled RF phase and rate, while the opposite phase reverses the normalized force. Conversely, the already strongly imbalanced 8:1 stack receives no robust increase from the sampled RF settings. A further reproducible discrete geometry/RF screen, independent numerical solver, sensitivity branches and slowly varying retention-compensation snapshots are reported in Section 5.4. The physical carrier, its RF coupling, and its relaxation rate remain unidentified; no physical operating frequency, absolute thrust, electrical-efficiency improvement, or demonstrated RF effect is claimed.

**Scope:** this is a proposed finite-frequency extension and synthetic calculation, separate from the independent core preprint. No reported experimental RF-thrust data are used. The RF waveform represents a prescribed local material response; it is not an assertion that a practical device realizes that response.

## 1. How RF could control a stack

The geometry study describes alternating low- and high-retained-charge response groups (L and H). RF potentially adds four independent control variables: local modulation amplitude, relative phase, modulation frequency, and envelope/duty cycle. It is the **local response of each layer**, not merely the voltage or phase at the terminals, that enters the model.

![Conceptual RF control of alternating response-site groups](../figures/rf-stack-control.svg)

![Calculated local response-tag waveforms for two alternating groups](../figures/rf-charge-modulation.svg)

| Control | What it changes in the effective model | Possible benefit |
|---|---|---|
| Mean retained/local electrical state | Mean tags and their spatial order | Set the static force bias; establish asymmetry. |
| RF amplitude | Mean-square field contribution and modulation of the tags | Vary the mean response; possibly rectify a nonlinear response or reduce it. |
| Relative phase | Temporal order of changes across the two layer groups | Change the circulation of the driven response, including possible sign reversal. |
| Frequency | Ratio of modulation time to the hypothetical carrier's local relaxation time | Control lag; distinguish a finite-rate response from an instantaneous one. |
| Envelope and duty cycle | Time dependence of amplitude, rates, and potentially charge retention | Proposed throttling, controlled transients and drive/hold comparisons; not yet simulated. |

The grouping and dimensionless response-site positions in this supplement follow the illustrative 2-, 8-, 12- and 24-site stack geometries. A response site is a mathematical element, not an independently established physical plate interface. The spatial overlap kernel and all its parameters remain hypotheses.

## 2. Electrical mixing: what RF adds to a prepared plate

### 2.1 Local field and charge-sensitive tag

Let the local electric field component relevant to the postulated tag be

```math
E_i(t)=E_{i,0}+\mathrm{Re}\{\widetilde E_i(\omega)e^{i\omega t}\}
       =E_{i,0}+E_{i,1}\cos(\omega t+\phi_i).
```

Here $`E_{i,0}`$ includes the bias and independently characterized retained-charge contribution, and $`E_{i,1}`$ is the local peak modulation amplitude. In the simple even-in-field tag of PT3.51,

```math
t_i(t)=\chi_i\left(\frac{E_i(t)}{E_{\ast}}\right)^2 .
```

With fixed real $`\chi_i`$, the exact expansion is

```math
t_i(t)=\frac{\chi_i}{E_{\ast}^2}
\left[E_{i,0}^2+\frac{E_{i,1}^2}{2}
+2E_{i,0}E_{i,1}\cos(\omega t+\phi_i)
+\frac{E_{i,1}^2}{2}\cos(2\omega t+2\phi_i)\right].
```

Consequences:

- RF can shift the **mean** tag by $`\chi_i E_{i,1}^2/(2E_{\ast}^2)`$, even if its electric field has zero mean. Unequal shifts among plates change spatial order. This is an algebraic consequence of the assumed square-law tag, not evidence of anomalous RF momentum transfer.
- A nonzero bias or retained field produces a fundamental component at $`\omega`$; without it, the ideal square law contains a mean term and a second harmonic at $`2\omega`$, not a fundamental term.
- Changing the sign of the *entire local field* leaves the tag unchanged. Changing only the applied modulation in the presence of a retained field does not generally leave it unchanged.
- Unequal modulation can increase the tag contrast; common-mode modulation need not do so. Changing RF amplitude is distinct from changing the trapped-charge distribution.

For realistic materials, two measured or hypothesized quantities must not be conflated: ordinary complex permittivity, and the unknown coefficient of the proposed coupling. The local-field transfer matrix can be written

```math
\widetilde E_i(\omega)=\sum_j \mathcal T_{ij}(\omega)\widetilde V_j(\omega).
```

The complex $`\mathcal T_{ij}`$ includes coupling among layers and their electrical dispersion. This is a characterization prescription, not a specified RF circuit. Commanded phase at an input is not necessarily the local phase; measure it. Complex dielectric properties and loss vary with frequency, material and temperature [1]. The simple tag model must be tested for dispersion, nonlinearities, and history dependence before these calculations can be translated to any apparatus.

### 2.2 Matched-average comparison used in the calculations

Define $`m_i=\overline{t_i}`$ and $`0\leq\eta_i\leq1`$, the fraction of the mean tag supplied by the AC mean-square contribution in the prescribed waveform. With $`\chi_i>0`$,

```math
t_i(\theta)=\left[\sqrt{(1-\eta_i)m_i}+\sqrt{2\eta_i m_i}\cos(\theta+\phi_i)\right]^2,
\quad\theta=\omega t.
```

Then $`\overline{t_i}=m_i`$ exactly. For aligned L/H sites with a common charge-to-field mapping, take

```math
m_L=\frac{0.4}{1+r^2},\qquad m_H=\frac{0.4r^2}{1+r^2}.
```

The ratio $`r=\sqrt{m_H/m_L}`$ refers to the mean-square-field proxy (an RMS charge-magnitude ratio only if the assumed common charge-to-field mapping is verified). It is not an asserted instantaneous charge ratio, a voltage prescription, or a measured dielectric state.

Holding $`m_L+m_H=0.4`$ per pair isolates RF modulation from simply raising the mean-square-field proxy. The baseline is the static stack with tags $`m_L,m_H`$. This is **not** equality of true total stored energy, dissipation, terminal real power, or RF input power. In a dense physical stack those quantities must be measured independently.

## 3. Time-dependent tensor and population dynamics

Retain the core tensor construction, for fixed source positions $`z_i`$. Time $`t`$ is physical time in the equations; the numerical examples use $`k_0t`$:

```math
H(z,t)=A_0\sum_i e^{-|z-z_i|/\ell}\left[D_i+t_i(t)P\right],
\quad
u=\tfrac12\mathrm{tr}(H^2),\quad
v=\det H,\quad w=Gv.
```

Here $`A_0`$ is a dimensionless source amplitude, $`\ell`$ is the hypothesized interaction range, $`D_i`$ is the rotated structural tensor, and $`P`$ is the charge-sensitive tensor. For the parallel-axis examples let $`X=\sum_i a_i`$, $`Y=\sum_i a_it_i(t)`$, $`a_i=A_0e^{-|z-z_i|/\ell}`$. Then

```math
u=(X^2+Y^2)/2,\quad v=\frac{Y(Y^2-3X^2)}{3\sqrt6}.
```

These sums are formed before calculating the nonlinear invariants. RF phase relationships therefore act on the collective tensor response; adding individual plate forces is not generally valid.

Use the established proposed PT3.51 rates (see [effective theory, section 5](theory.md#5-driven-two-state-kinetics-and-the-force-law)):

```math
k_a^+=k_0e^{a\beta u+w/2+a\delta},\qquad
k_a^-=k_0e^{a\beta u-w/2-a\delta},\qquad a=\pm1 .
```

Let

```math
\kappa=\sum_a(k_a^++k_a^-)
=2k_0[e^{w/2}\cosh(\beta u+\delta)+e^{-w/2}\cosh(\beta u-\delta)],
```

```math
b(u)=2\mathrm{atanh}[\tanh(\beta u)\tanh\delta],\qquad
p_{\ast}(z,t)=\frac{1}{1+e^{-[w(z,t)+b(u(z,t))]}}.
```

For a fixed translated-source position, a local Markovian extension is

```math
\frac{\partial p}{\partial t}=\kappa(z,t)[p_{\ast}(z,t)-p(z,t)].
```

The instantaneous steady occupation $`p_{\ast}`$ differs from the actual $`p`$ when relaxation is finite. Its local relaxation time is $`\tau_p=1/\kappa`$; the base rate $`k_0`$ sets the unknown overall rate scale. This is a proposed equation of motion for the hypothesized population, not a measured RF response.

The conditional instantaneous generalized source force in this extension is

```math
F(t)=-\rho_{\rm ext}\Theta A
\int_{-\infty}^{\infty}p(z,t)\partial_z w(z,t)\,dz.
```

The common sector free-energy derivative cancels if distant endpoints match at each time. Here $`\rho_{\rm ext}\Theta`$ is an unknown pressure scale and $`A`$ is the defined interaction area. The signed dimensionless average is

```math
\boxed{
\overline{\mathcal F}=\frac{\overline F}{\rho_{\rm ext}\Theta A}
=-\frac1T\int_0^T dt\int_{-\infty}^{\infty}dz~
p(z,t)\partial_z w(z,t)
}
```

where $`T=2\pi/\omega`$. For slowly varying excitation, substitute $`p=p_{\ast}`$ and average the spatial-loop force over one period. At finite frequency, transport, RF momentum exchange, spatial memory, reaction and complete dynamical closure are not derived by this local equation. In particular, a moving source may require an advection/transport term. The expression is a testable candidate extension, not a completed physical RF theory. Literature on driven statistical forces motivates investigating rates and nonadditivity [2]; work on periodically driven stochastic systems motivates studying time ordering and no-pumping conditions [3]. Neither validates this force law or identifies its carrier.

## 4. Small-signal derivation and phase control

Write a steady state with subscript 0 and let a small dimensionless amplitude $`\epsilon`$ multiply the first harmonic. For example,

```math
w=w_0+\epsilon\mathrm{Re}[\widehat w e^{i\omega t}]
+\epsilon^2 w_{2,0}+\text{second harmonics}+\cdots .
```

Use the same expansion for $`u,p,\kappa`$. Let $`p_0=[1+e^{-(w_0+b(u_0))}]^{-1}`$, $`b'_0=db/du|_{u_0}`$, and $`\widehat s=\widehat w+b'_0\widehat u`$. Linearizing the master equation gives

```math
\widehat p_{\ast} = p_0(1-p_0)\widehat s,\qquad
\boxed{\widehat p=\frac{\kappa_0}{\kappa_0+i\omega}\,\widehat p_{\ast}}.
```

The transfer function yields

```math
|\widehat p/\widehat p_{\ast}|=[1+(\omega/\kappa_0)^2]^{-1/2},
\qquad \arg(\widehat p/\widehat p_{\ast})=-\arctan(\omega/\kappa_0).
```

At a fixed point, fast modulation diminishes population following and changes its phase. The rates depend on position and preparation, so $`\omega/\kappa_0`$ is generally not uniform across the stack.

For a complete second-order mean correction, define

```math
p_{\ast ,2,0}=p_0(1-p_0)
\left[w_{2,0}+b'_0u_{2,0}+\tfrac14 b''_0|\widehat u|^2\right]
+\tfrac14p_0(1-p_0)(1-2p_0)|\widehat s|^2.
```

Averaging the second-order population equation yields

```math
p_{2,0}=p_{\ast ,2,0}+\frac{1}{2\kappa_0}
\mathrm{Re}\left[\widehat\kappa(\widehat p_{\ast}-\widehat p)^{\ast}\right].
```

Thus the first nonzero mean change from a zero-mean small modulation is generally quadratic:

```math
\Delta\overline{\mathcal F}=-\epsilon^2\int dz
\left[p_{2,0}\partial_z w_0+p_0\partial_z w_{2,0}
+\tfrac12\mathrm{Re}\left(\widehat p(\partial_z\widehat w)^{\ast}\right)\right]+O(\epsilon^3).
```

The terms distinguish a shifted average state, a shifted average gap, and phase-sensitive correlations. A positive result is not guaranteed; the integrand can have either sign. The often-cited phase lag by itself is not sufficient evidence of enhancement. For large modulation depth the full time-dependent numerical integral, rather than this truncated expansion, must be used.

### Symmetry and limiting cases

Suppose an even stack has mirror-symmetric positions and aligned identical structural tensors, with equal mean tags and equal modulation depths in the two groups. Reflection exchanges L and H. For a reflection-even waveform (including the prescribed DC-plus-cosine field after squaring), displaced by phase # Radio-frequency control of PT3.51 plate stacks

**Supplementary research proposal · Brad Hammerstron, independent researcher · 22 December 2026**

[Main preprint](../pdfs/Buhler-PT3.51-main.pdf) · [Effective theory](theory.md) · [Geometry study](geometry-exploration.md) · [Numerical report](../results/rf-control.json) · [Reproduction code](../scripts/reproduce_rf.mjs)

## In plain language

- RF may change the **timing** and size of a layer's electrical response. Under the assumed finite-rate population dynamics, phase changes can reinforce the signed mean force, cancel it or reverse it.
- It is not a universal amplifier. The original 1.870× result is for a moderately imbalanced 1.5:1 preparation, and an already strongly imbalanced static example has a larger normalized force.
- The model does not establish a physical operating frequency, absolute force, electrical efficiency, or an actual RF-controlled interaction. The unknown field and its response rate still have to be measured.

## Abstract

Radio-frequency (RF) electrical excitation gives a potential additional means of controlling the spatial charge-dependent response of the PT3.51 stack. This supplement derives the quadratic mixing of local electric fields, the phase-sensitive response of a finite-rate two-sector population, and a conditional time-averaged force. Independently commanded alternating layer groups may change mean force, suppress it, or reverse its direction without mechanically changing the stack. In an illustrative 24-response-site geometry, a moderate mean field-magnitude proxy ratio of 1.5:1 yields a 1.870-fold normalized force at one sampled RF phase and rate, while the opposite phase reverses the normalized force. Conversely, the already strongly imbalanced 8:1 stack receives no robust increase from the sampled RF settings. A further reproducible discrete geometry/RF screen, independent numerical solver, sensitivity branches and slowly varying retention-compensation snapshots are reported in Section 5.4. The physical carrier, its RF coupling, and its relaxation rate remain unidentified; no physical operating frequency, absolute thrust, electrical-efficiency improvement, or demonstrated RF effect is claimed.

**Scope:** this is a proposed finite-frequency extension and synthetic calculation, separate from the independent core preprint. No reported experimental RF-thrust data are used. The RF waveform represents a prescribed local material response; it is not an assertion that a practical device realizes that response.

## 1. How RF could control a stack

The geometry study describes alternating low- and high-retained-charge response groups (L and H). RF potentially adds four independent control variables: local modulation amplitude, relative phase, modulation frequency, and envelope/duty cycle. It is the **local response of each layer**, not merely the voltage or phase at the terminals, that enters the model.

![Conceptual RF control of alternating response-site groups](../figures/rf-stack-control.svg)

![Calculated local response-tag waveforms for two alternating groups](../figures/rf-charge-modulation.svg)

| Control | What it changes in the effective model | Possible benefit |
|---|---|---|
| Mean retained/local electrical state | Mean tags and their spatial order | Set the static force bias; establish asymmetry. |
| RF amplitude | Mean-square field contribution and modulation of the tags | Vary the mean response; possibly rectify a nonlinear response or reduce it. |
| Relative phase | Temporal order of changes across the two layer groups | Change the circulation of the driven response, including possible sign reversal. |
| Frequency | Ratio of modulation time to the hypothetical carrier's local relaxation time | Control lag; distinguish a finite-rate response from an instantaneous one. |
| Envelope and duty cycle | Time dependence of amplitude, rates, and potentially charge retention | Proposed throttling, controlled transients and drive/hold comparisons; not yet simulated. |

The grouping and dimensionless response-site positions in this supplement follow the illustrative 2-, 8-, 12- and 24-site stack geometries. A response site is a mathematical element, not an independently established physical plate interface. The spatial overlap kernel and all its parameters remain hypotheses.

## 2. Electrical mixing: what RF adds to a prepared plate

### 2.1 Local field and charge-sensitive tag

Let the local electric field component relevant to the postulated tag be

```math
E_i(t)=E_{i,0}+\mathrm{Re}\{\widetilde E_i(\omega)e^{i\omega t}\}
       =E_{i,0}+E_{i,1}\cos(\omega t+\phi_i).
```

Here $`E_{i,0}`$ includes the bias and independently characterized retained-charge contribution, and $`E_{i,1}`$ is the local peak modulation amplitude. In the simple even-in-field tag of PT3.51,

```math
t_i(t)=\chi_i\left(\frac{E_i(t)}{E_{\ast}}\right)^2 .
```

With fixed real $`\chi_i`$, the exact expansion is

```math
t_i(t)=\frac{\chi_i}{E_{\ast}^2}
\left[E_{i,0}^2+\frac{E_{i,1}^2}{2}
+2E_{i,0}E_{i,1}\cos(\omega t+\phi_i)
+\frac{E_{i,1}^2}{2}\cos(2\omega t+2\phi_i)\right].
```

Consequences:

- RF can shift the **mean** tag by $`\chi_i E_{i,1}^2/(2E_{\ast}^2)`$, even if its electric field has zero mean. Unequal shifts among plates change spatial order. This is an algebraic consequence of the assumed square-law tag, not evidence of anomalous RF momentum transfer.
- A nonzero bias or retained field produces a fundamental component at $`\omega`$; without it, the ideal square law contains a mean term and a second harmonic at $`2\omega`$, not a fundamental term.
- Changing the sign of the *entire local field* leaves the tag unchanged. Changing only the applied modulation in the presence of a retained field does not generally leave it unchanged.
- Unequal modulation can increase the tag contrast; common-mode modulation need not do so. Changing RF amplitude is distinct from changing the trapped-charge distribution.

For realistic materials, two measured or hypothesized quantities must not be conflated: ordinary complex permittivity, and the unknown coefficient of the proposed coupling. The local-field transfer matrix can be written

```math
\widetilde E_i(\omega)=\sum_j \mathcal T_{ij}(\omega)\widetilde V_j(\omega).
```

The complex $`\mathcal T_{ij}`$ includes coupling among layers and their electrical dispersion. This is a characterization prescription, not a specified RF circuit. Commanded phase at an input is not necessarily the local phase; measure it. Complex dielectric properties and loss vary with frequency, material and temperature [1]. The simple tag model must be tested for dispersion, nonlinearities, and history dependence before these calculations can be translated to any apparatus.

### 2.2 Matched-average comparison used in the calculations

Define $`m_i=\overline{t_i}`$ and $`0\leq\eta_i\leq1`$, the fraction of the mean tag supplied by the AC mean-square contribution in the prescribed waveform. With $`\chi_i>0`$,

```math
t_i(\theta)=\left[\sqrt{(1-\eta_i)m_i}+\sqrt{2\eta_i m_i}\cos(\theta+\phi_i)\right]^2,
\quad\theta=\omega t.
```

Then $`\overline{t_i}=m_i`$ exactly. For aligned L/H sites with a common charge-to-field mapping, take

```math
m_L=\frac{0.4}{1+r^2},\qquad m_H=\frac{0.4r^2}{1+r^2}.
```

The ratio $`r=\sqrt{m_H/m_L}`$ refers to the mean-square-field proxy (an RMS charge-magnitude ratio only if the assumed common charge-to-field mapping is verified). It is not an asserted instantaneous charge ratio, a voltage prescription, or a measured dielectric state.

Holding $`m_L+m_H=0.4`$ per pair isolates RF modulation from simply raising the mean-square-field proxy. The baseline is the static stack with tags $`m_L,m_H`$. This is **not** equality of true total stored energy, dissipation, terminal real power, or RF input power. In a dense physical stack those quantities must be measured independently.

## 3. Time-dependent tensor and population dynamics

Retain the core tensor construction, for fixed source positions $`z_i`$. Time $`t`$ is physical time in the equations; the numerical examples use $`k_0t`$:

```math
H(z,t)=A_0\sum_i e^{-|z-z_i|/\ell}\left[D_i+t_i(t)P\right],
\quad
u=\tfrac12\mathrm{tr}(H^2),\quad
v=\det H,\quad w=Gv.
```

Here $`A_0`$ is a dimensionless source amplitude, $`\ell`$ is the hypothesized interaction range, $`D_i`$ is the rotated structural tensor, and $`P`$ is the charge-sensitive tensor. For the parallel-axis examples let $`X=\sum_i a_i`$, $`Y=\sum_i a_it_i(t)`$, $`a_i=A_0e^{-|z-z_i|/\ell}`$. Then

```math
u=(X^2+Y^2)/2,\quad v=\frac{Y(Y^2-3X^2)}{3\sqrt6}.
```

These sums are formed before calculating the nonlinear invariants. RF phase relationships therefore act on the collective tensor response; adding individual plate forces is not generally valid.

Use the established proposed PT3.51 rates (see [effective theory, section 5](theory.md#5-driven-two-state-kinetics-and-the-force-law)):

```math
k_a^+=k_0e^{a\beta u+w/2+a\delta},\qquad
k_a^-=k_0e^{a\beta u-w/2-a\delta},\qquad a=\pm1 .
```

Let

```math
\kappa=\sum_a(k_a^++k_a^-)
=2k_0[e^{w/2}\cosh(\beta u+\delta)+e^{-w/2}\cosh(\beta u-\delta)],
```

```math
b(u)=2\mathrm{atanh}[\tanh(\beta u)\tanh\delta],\qquad
p_{\ast}(z,t)=\frac{1}{1+e^{-[w(z,t)+b(u(z,t))]}}.
```

For a fixed translated-source position, a local Markovian extension is

```math
\frac{\partial p}{\partial t}=\kappa(z,t)[p_{\ast}(z,t)-p(z,t)].
```

The instantaneous steady occupation $`p_{\ast}`$ differs from the actual $`p`$ when relaxation is finite. Its local relaxation time is $`\tau_p=1/\kappa`$; the base rate $`k_0`$ sets the unknown overall rate scale. This is a proposed equation of motion for the hypothesized population, not a measured RF response.

The conditional instantaneous generalized source force in this extension is

```math
F(t)=-\rho_{\rm ext}\Theta A
\int_{-\infty}^{\infty}p(z,t)\partial_z w(z,t)\,dz.
```

The common sector free-energy derivative cancels if distant endpoints match at each time. Here $`\rho_{\rm ext}\Theta`$ is an unknown pressure scale and $`A`$ is the defined interaction area. The signed dimensionless average is

```math
\boxed{
\overline{\mathcal F}=\frac{\overline F}{\rho_{\rm ext}\Theta A}
=-\frac1T\int_0^T dt\int_{-\infty}^{\infty}dz~
p(z,t)\partial_z w(z,t)
}
```

where $`T=2\pi/\omega`$. For slowly varying excitation, substitute $`p=p_{\ast}`$ and average the spatial-loop force over one period. At finite frequency, transport, RF momentum exchange, spatial memory, reaction and complete dynamical closure are not derived by this local equation. In particular, a moving source may require an advection/transport term. The expression is a testable candidate extension, not a completed physical RF theory. Literature on driven statistical forces motivates investigating rates and nonadditivity [2]; work on periodically driven stochastic systems motivates studying time ordering and no-pumping conditions [3]. Neither validates this force law or identifies its carrier.

## 4. Small-signal derivation and phase control

Write a steady state with subscript 0 and let a small dimensionless amplitude $`\epsilon`$ multiply the first harmonic. For example,

```math
w=w_0+\epsilon\mathrm{Re}[\widehat w e^{i\omega t}]
+\epsilon^2 w_{2,0}+\text{second harmonics}+\cdots .
```

Use the same expansion for $`u,p,\kappa`$. Let $`p_0=[1+e^{-(w_0+b(u_0))}]^{-1}`$, $`b'_0=db/du|_{u_0}`$, and $`\widehat s=\widehat w+b'_0\widehat u`$. Linearizing the master equation gives

```math
\widehat p_{\ast} = p_0(1-p_0)\widehat s,\qquad
\boxed{\widehat p=\frac{\kappa_0}{\kappa_0+i\omega}\,\widehat p_{\ast}}.
```

The transfer function yields

```math
|\widehat p/\widehat p_{\ast}|=[1+(\omega/\kappa_0)^2]^{-1/2},
\qquad \arg(\widehat p/\widehat p_{\ast})=-\arctan(\omega/\kappa_0).
```

At a fixed point, fast modulation diminishes population following and changes its phase. The rates depend on position and preparation, so $`\omega/\kappa_0`$ is generally not uniform across the stack.

For a complete second-order mean correction, define

```math
p_{\ast ,2,0}=p_0(1-p_0)
\left[w_{2,0}+b'_0u_{2,0}+\tfrac14 b''_0|\widehat u|^2\right]
+\tfrac14p_0(1-p_0)(1-2p_0)|\widehat s|^2.
```

Averaging the second-order population equation yields

```math
p_{2,0}=p_{\ast ,2,0}+\frac{1}{2\kappa_0}
\mathrm{Re}\left[\widehat\kappa(\widehat p_{\ast}-\widehat p)^{\ast}\right].
```

Thus the first nonzero mean change from a zero-mean small modulation is generally quadratic:

```math
\Delta\overline{\mathcal F}=-\epsilon^2\int dz
\left[p_{2,0}\partial_z w_0+p_0\partial_z w_{2,0}
+\tfrac12\mathrm{Re}\left(\widehat p(\partial_z\widehat w)^{\ast}\right)\right]+O(\epsilon^3).
```

The terms distinguish a shifted average state, a shifted average gap, and phase-sensitive correlations. A positive result is not guaranteed; the integrand can have either sign. The often-cited phase lag by itself is not sufficient evidence of enhancement. For large modulation depth the full time-dependent numerical integral, rather than this truncated expansion, must be used.

### Symmetry and limiting cases

Suppose an even stack has mirror-symmetric positions and aligned identical structural tensors, with equal mean tags and equal modulation depths in the two groups. Reflection exchanges L and H. \phi`$, time reflection around the midpoint of the phase exchanges the two instantaneous electrical configurations. More generally the joint tag distribution over one period must be invariant under exchanging the groups; an arbitrary identical but time-asymmetric waveform need not have this symmetry. The instantaneous quasistatic force changes sign under spatial reflection; their cycle average therefore vanishes **for any relative phase in the quasistatic limit**.

For the finite-rate equation, time reflection no longer preserves dissipative dynamics; the same proof does not force zero. Spatial reflection combined with a time *translation* maps $`+\phi`$ to $`-\phi`$, giving the conditional relation

```math
\overline{\mathcal F}(-\phi)=-\overline{\mathcal F}(+\phi)
```

for equal mean tags and identical waveforms. At $`\phi=0`$ or $`\pi`$ the cycle is mapped to itself, so the mean remains zero. In the fast-drive limit the occupation tends to $`p_\infty(z)=\overline{\kappa p_{\ast}}/\overline{\kappa}`$. For the exchange-symmetric equal-mean case it is mirror-even, while the mean spatial gap derivative is mirror-odd; the mean force again tends to zero. For asymmetric waveforms, neither limiting null follows at general phase; zero and half-cycle phase shifts still exchange the groups under a time translation. An intermediate response maximum is a relaxation phenomenon in this example, **not a demonstrated RF resonance**.

## 5. Numerical study: can RF increase or reverse the force?

### 5.1 Declared inputs and algorithm

- $`A_0=0.25,\;G=\beta=\delta=1,\;\ell=k_0=1`$ in normalized variables, with all axes parallel. Varying $`\delta`$ is not part of the main sweep.
- Number of effective response sites: 2, 8, 12, 24. Within-pair spacings $`s/\ell=0.415,\;0.230,\;0.240,\;0.265`$ respectively; between-pair spacing $`0.05\ell`$ for multiple pairs. These are fixed legacy illustrative presets, not current static-grid optima or physical dimensions. The 0.265ℓ 24-site preset was omitted by the previous coarse static grid; the extended geometry study includes it.
- Compare static $`r=1,1.5,3,8`$; main matched-mean RF comparisons at $`r=1.5,8`$. Sample $`\eta_L,\eta_H\in\{0,0.25,0.5\}`$ in stated combinations, and several phases.
- The normalized angular frequency is $`\Omega=\omega/k_0`$. The code solves the periodic population at each spatial sample using the exact affine map on piecewise-constant time intervals: $`p_{\rm end}=p_{\ast}+(p_{\rm start}-p_{\ast})e^{-\kappa\Delta t}`$. The affine map over a period is $`p_T=A p_0+B`$; its fixed point is $`p_0=B/(1-A)`$. Use the interval-average population rather than transient values. This avoids assuming a steady solution has been reached by any particular number of cycles.
- Use midpoint spatial quadrature split exactly at each response site and analytic derivatives $`\partial_z w`$ on each open interval. Tails extend $`16\ell`$ beyond both ends, with midpoint time samples (128 phase steps and max spatial step $`0.04\ell`$). Selected cases are refined to 256 and 512 phase steps and $`0.02\ell`$, $`0.01\ell`$ spatial steps.
- Raw signed normalized force is not in newtons. The report stores all sampled configurations rather than reporting only favorable cases.

### 5.2 RF as a direction-control input

![Calculated signed response versus normalized frequency; phase reversal reverses sign in the equal-mean case](../figures/rf-phase-frequency.svg)

The equal-mean 24-site model has essentially zero static and quasistatic average response regardless of phase. Under the additional finite-rate assumption, opposite phase sequences yield opposite mean responses. At $`\Omega=100`$ a refined calculation at $`+90^\circ`$ gives $`+0.00607309`$, while $`-90^\circ`$ gives $`-0.00607309`$. Zero and 180-degree relative phase remain null, as do the vanishing-frequency and infinite-frequency limits for this symmetric example. One may therefore investigate electronic direction control without mechanically reversing the stack, conditional on measured local phase, rate and force coupling.

![Calculated phase control at fixed frequency and several mean charge ratios](../figures/rf-phase-control.svg)

For the illustrated 24-site stack with moderate mean tag imbalance $`r=1.5`$, $`\eta_L=\eta_H=0.25`$, the $`+90^\circ`$ phase at $`\Omega=100`$ increases the signed average, while $`-90^\circ`$ reverses it relative to the positive static state. The phase curve is not assumed sinusoidal; the plot comes from a 15-degree sample grid. The 8:1 comparison stays positive in this sampled phase sweep and does not show a gain. The control direction and enhancement depend on which group is advanced, geometry, electrical state, and kinetics.

### 5.3 Does RF increase thrust?

The strongest refined examples below are **normalized model calculations**, not measured forces.

| 24-site calculation | Mean charge proxy | RF prescription in normalized variables | Mean signed normalized force | Relative to matched static |
|---|---:|---|---:|---:|
| Static moderate imbalance | 1.5:1 | RF off | 0.00496243 | 1.000× |
| Positive phase drive | 1.5:1 | $`\eta_L=\eta_H=0.25,\phi=+90^\circ,\Omega=100`$ | 0.00927830 | **1.870×** |
| Negative phase drive | 1.5:1 | same, $`\phi=-90^\circ`$ | −0.00104732 | **−0.211×** |
| Suppression | 1.5:1 | $`\eta_L=0,\eta_H=0.5,\Omega=10`$ | 0.00140567 | 0.283× |
| Static strong imbalance | 8:1 | RF off | 0.01249559 | 1.000× |
| Strong imbalance with positive phase drive | 8:1 | $`\eta_L=\eta_H=0.25,\phi=+90^\circ,\Omega=100`$ | 0.01016935 | 0.814× |

The best sampled strong-imbalance case used only L-group modulation and returned 1.000096× at the refined resolution; the difference is too small to establish useful enhancement. The moderately imbalanced RF example, despite its ~87% relative gain, remains below the sampled strong-imbalance static force. No multiplication of the geometry-study extrapolations by 1.870 is justified. In particular **do not apply an 87% gain automatically to the optimized 8:1 stack**.

The simulations give experimentally distinguishable mechanisms:

1. **Static redistribution:** unequal RF mean-square shifts change charge-sensitive tags, so a stack can gain force even in the quasistatic limit if its previous spatial pattern was ineffective.
2. **Nonlinear waveform rectification:** average force need not equal force evaluated at average tags, even with fixed mean tag sum.
3. **Finite-rate phase control:** time-ordered activation and lag create a phase-dependent correction that can reinforce or oppose the static response; the 24-site numerical example illustrates both.
4. **Direct modulation of the hidden drive or coupling:** a further hypothesis could permit $`\delta(t)=\delta_0+\delta_\omega\cos(\omega t+\phi_\delta)`$ or frequency-dependent $`G,\beta,\ell`$. Such effects could enhance, suppress or reshape response, but they are not included or established by this calculation. Their transfer functions require independent measurement.

The three numerical mechanisms do not imply a resonance at any known MHz or GHz value. Neither $`k_0`$ nor the physical $`\ell`$ has been measured; $`\Omega=100`$ cannot be converted to hertz until the carrier's rate scale is independently characterized. A practical RF carrier and a slower envelope are distinct frequencies; which, if either, couples to the relevant response is an open question.

### 5.4 Expanded numerical checks and exploratory controls (repository revision 3.51.1)

These additions preserve the original prescribed unit-weight response sites. The physical site definition and continuum weighting are explained in the [effective theory](theory.md) and [derivations](derivations.md). These studies do not establish a physical calibration or equate response sites with manufactured plates.

**Independent solver and a numerical bound.** The supplementary code also integrates the same local population equation using an implicit midpoint step, rather than the original exponential propagator. For a step of duration $`h`$ with fixed target $`p_{\ast}`$ and rate $`\kappa`$,

```math
p_{j+1}=\frac{(1-\kappa h/2)p_j+\kappa h p_{\ast}}{1+\kappa h/2}.
```

The interval-average approximation in this method is $`(p_j+p_{j+1})/2`$. Its periodic affine map is solved independently. The midpoint scheme is not positivity-preserving for arbitrarily large time steps; the reported agreement pertains to the resolved selected cases. For matched spatial endpoints and populations between zero and one,

```math
\left|\mathcal F(t)\right|
=\left|\int (p-1/2)\partial_z w\,dz\right|
\leq \frac12\int|\partial_z w|\,dz .
```

Time averaging preserves the bound by the triangle inequality. It is an internal consistency bound of the force ansatz, not an estimate of physical thrust.

The four selected 24-site cases passed this bound and agreement between exponential and midpoint integration. The largest relative solver difference was 0.0037%; extending the numerical tail from 16 to 20 interaction lengths did not alter the tested values at reported precision. This checks independent temporal discretizations of the *same proposed* ODE, not independent physical models.

**Joint geometry and RF screen.** At 24 sites we sampled 144 combinations: within-pair centre spacings 0.20 and 0.265 interaction lengths, between-pair centre spacings 0.05 and 0.20, mean field-proxy ratios $`r=1.5,3,8`$, both-group RF fractions 0.10 and 0.25, phases −90°, 0°, +90°, and normalized frequencies 10 and 100. The common mean tag sum is unchanged. Screened results were ranked by signed normalized force and by the ratio to each setting's own static reference, with selected candidates refined to 512 phase intervals and 0.01 interaction-length spatial intervals. This is a discrete screen, not a continuous or global optimum.

| Scenario | Normalized signed mean force | Matched static reference | Multiple of its own static reference |
|---|---:|---:|---:|
| Original moderate-imbalance example (0.265, 0.05) | 0.00927830 | 0.00496243 | 1.870× |
| Coarse-screen winner (subsequently refined), 0.20, 0.05, 1.5:1, fraction 0.25, +90°, normalized rate 100 | 0.01150206 | 0.00454893 | 2.529× |
| Original strong-imbalance static reference (0.265, 0.05, 8:1) | 0.01249559 | 0.01249559 | 1.000× |

The second configuration won both signed-force and matched-ratio rankings on the coarse screen; only the selected candidate was refined, so a definitive refined ordering of all sampled cases has not been established. Its screened coarse force was 0.01156560; its refined value differs by approximately 0.55%. It exceeds the moderate example but remains below the original strongly imbalanced static reference. No known operating frequency follows without calibrating the relaxation rate. The entire grid is in [rf-joint-screen.csv](../results/rf-joint-screen.csv).

**Constitutive and geometry sensitivity.** We separately vary the source amplitude, gap law and spacing. With dimensionless constants fixed to one except where noted, gap alternatives are $`w=v(1+c u)`$ or $`w=v/(1+s u)`$. They are deliberately hypothetical corrections used to probe robustness; neither is a derived field mechanism. The first introduces a higher-order response; the second attenuates it at large u. For the original moderate stack, fixed 25% RF fractions, +90° phase, normalized frequency 100, and matched mean tags:

| Variant | RF/static ratio |
|---|---:|
| Original cubic gap | 1.870 |
| Source amplitude 0.20 instead of 0.25 | 0.993 |
| Source amplitude 0.30 | 2.338 |
| Positive higher-order correction, c = 0.1 | 2.659 |
| Negative higher-order correction, c = −0.1 | 1.186 |
| Attenuated gap, s = 0.25 | 1.057 |
| Attenuated gap, s = 1 | 0.775 |
| Between-pair centre spacing 0.20 instead of 0.05 | 0.897 |

The same modulation can reinforce or weaken the response as the assumed coupling changes. A robust operation point cannot be selected without independent calibration and uncertainty. The [full sensitivity table](../results/rf-sensitivity.csv) also includes the strong-imbalance stack. In accordance with the core rescaling equivalence, varying source amplitude here means varying it **at fixed** gap and rate coefficients; it is not an independent measurement of those coefficients.

**Could RF regulate a declining response?** In a family of slowly changing snapshots, let the originally retained local field magnitude fall to a fraction $`\lambda`$ of its initial value. If RF contributes an ideal local mean-square fraction $`\eta=1-\lambda^2`$, the prescribed mean square of each group's field is restored relative to the original preparation. The population still responds to the waveform, not solely to that restored average. This assumes a common loss factor, controllable local waveforms and changes slow relative to the computed periodic state; it is not a feedback-controller model, proof of trapped-charge replenishment, or power/energy balance.

![Calculated response under a hypothetical declining retained-field fraction and mean-square compensation](../figures/rf-retention-control.svg)

At 80% remaining field magnitude, the RF-off force is about 0.680× the initial force, the 0° phase case 0.780×, +90° 2.121×, and −90° −0.457× under the assumed RF law. Equal mean-square compensation does not guarantee constant force. A candidate physical system could test whether a calibrated feedback loop holds a **measured** force setpoint while independently tracking charge profile, local electrical response, RF power, losses and reaction forces. It would require a measured control transfer function, stability and actuator constraints, and randomized controls, not merely these snapshots. [Snapshot dataset](../results/rf-retention.csv).

### 5.5 Asymmetric waveform study (repository revision 3.51.2)

A second review identified the **reflection-symmetry premise** in the quasistatic null. The instantaneous force for mirror-equivalent groups is antisymmetric on exchanging their tags. Its time average vanishes when the joint distribution of the two tags is exchange-symmetric; equal means alone do not guarantee exchange symmetry. For example an equal-mean three-state tag cycle advancing one group by one third of the period samples the ordered states (0, 0.2), (0.2, 0.4), (0.4, 0). Their reverse order generally gives a different instantaneous force; the average need not vanish. Exchanging the groups changes the sign of the quasistatic mean. The model evaluates this counterexample numerically in a two-site sample, separately from the continuous waveform screen.

To investigate a smooth, physically interpretable local-field **proxy**, use the dimensionless harmonic shape

```math
f_{\xi,\gamma}(\theta)=
\frac{\cos\theta+\xi\cos(2\theta+\gamma)}{\sqrt{1+\xi^2}},
\qquad \overline f=0,\quad \overline{f^2}=1/2.
```

For both groups with the same shape, normalized frequency and local AC fraction, prescribe the tags

```math
t_i(\theta)=
[\sqrt{(1-\eta)m_i}+\sqrt{2\eta m_i}\,f_{\xi,\gamma}(\theta+\phi_i)]^2,
\qquad \overline{t_i}=m_i .
```

The relative phase advances the H waveform, with L's phase zero. A second harmonic of amplitude ratio ξ=0.5 introduces a reflection-even waveform for γ=0 or a time-asymmetric waveform for γ=±90°. Varying γ changes waveform shape at fixed mean-square proxy; it is not a change in calibrated input power. This construction also changes the tag harmonics and requires an independently measured local response rather than prescribed terminal harmonics.

**Quasistatic validity.** For local target occupation and actual occupation, let e=p−p*. Then

```math
\dot e=-\kappa e-\dot p_{\ast}.
```

For a smooth periodic steady solution with κ positive, the integrating-factor representation bounds the tracking error by the supremum of |dot p*|/κ. The bound follows because the normalized positive exponential relaxation kernel integrates to one when the derivative term is written as κ times this ratio. Thus small frequency relative to a base rate alone is insufficient; rapidly changing target waveforms can fail quasistatic tracking. The new calculation reports a **sampled** target-slope/rate diagnostic per normalized angular frequency; it is not an exact derivative supremum.

**Symmetry controls.** For identical waveforms and equal means, exchange plus time translation gives opposite signed average for opposite phase in both quasistatic and finite-rate dynamics. Zero and half-cycle shifts remain null. Reflection-even shapes have zero quasistatic response at all phases. Time reversal of a waveform at fixed phase reverses the quasistatic sign, not generally the finite-rate response. Nonzero responses for the asymmetric waveform are conditional predictions, not evidence of observed RF thrust.

The new [reproduction program](../scripts/reproduce_asymmetric_rf.py) is independent Python code using analytic spatial derivatives, interval-midpoint quadrature split at each site, and the periodic affine population propagator. It compares the sinusoid, even bichromatic shape and both time-asymmetric bichromatic shapes at 25% mean AC tag fraction. It covers one 2-site preset and three 24-site presets (within-pair spacings 0.20, 0.265 and 0.30 interaction lengths, between-pair 0.05) with mean-field proxy ratios 1, 1.5 and 8 for 24 sites, nine phases and normalized angular frequencies 0, 10, 100 and 1000 (zero means instantaneous quasistatic population). Selected cases are refined in space and time; the finite coarse grid is not an optimization of arbitrary waveform shapes. The code checks exchange/phase reversal, symmetric and zero/antiphase nulls, the three-state counterexample, matched mean tags, population bounds, the half-total-variation bound and numerical convergence. Compare the largest signed response as well as each candidate's relative response to its **own** static reference. Ratios around a symmetry-null static baseline are not reported. Results are synthetic, unit structural weight, and neither establish an RF operating frequency nor imply power or efficiency improvements.

![Conditional waveform-shape and phase comparisons at equal mean tags](../figures/rf-asymmetric.svg)


**Native numerical results.** The 1,440-row screen (360 waveform/geometry/preparation/phase combinations evaluated at four frequencies) passed all ten numerical checks. In the equal-mean 24-site preset at +90° group phase, the refined comparison is:

| Local shape | Quasistatic signed response | Finite response Ω = 100 |
|---|---:|---:|
| Sinusoid | numerical zero | 0.00607267 |
| Reflection-even bichromatic | numerical zero | 0.00701487 |
| Time-asymmetric +90° harmonic shape | +0.000206887 | 0.00456440 |
| Time-asymmetric −90° harmonic shape | −0.000206887 | 0.00544405 |

The time-asymmetric waveform therefore produces a finite quasistatic mean in this specified synthetic model, while the reflection-even shapes preserve the null. Reversing group phase reverses the complete signed mean in the equal-tag cases. The separate three-state quasistatic example at two sites yields approximately −2.787 × 10⁻⁷, and +2.787 × 10⁻⁷ when the groups are exchanged.

The coarse-screen winners, subsequently refined (not all candidates refined), are:

| Ranking | Mean field proxy | Shape | Ω | Refined mean normalized force | Relative to own static comparator |
|---|---:|---|---:|---:|---:|
| Largest signed force | 8:1 | Reflection-even bichromatic | 1000 | 0.03075697 | 2.684× |
| Largest matched ratio | 1.5:1 | Reflection-even bichromatic | 1000 | 0.02370533 | 5.210× |
| Largest signed asymmetric-waveform candidate | 8:1 | Time-asymmetric −90° harmonic shape | 1000 | 0.02433560 | 2.124× |

All three use the 24-site 0.20ℓ / 0.05ℓ preset and +90° group phase. The reflection-even bichromatic waveform gives the highest sampled value; its enhancement is not evidence that time asymmetry is necessary for finite-rate enhancement. The 8:1 case now exceeds the original strongly imbalanced static illustrative force of 0.01249559, but the comparison is not at independently matched power, material-response resources or a characterized physical carrier. The frequency of each winning sampled candidate lies at the upper boundary of this grid; its peak frequency has not been established. Higher-order gap dependence and saturation can change the comparison, as in the earlier sensitivity study. The new results do not validate the constitutive law at the high overlapping tensor amplitudes sampled.

**Independent high-frequency audit.** An implicit midpoint population step at 768 phase samples reproduced the three refined responses with relative differences no greater than 0.000489% (maximum across the three cases). For the 8:1 and 1.5:1 reflection-even candidates, the high-frequency limiting normalized responses based on the rate-weighted population p∞ are 0.03056182 and 0.01877243; dividing by their own static references gives approximately 2.667× and 4.126×. The simulations at Ω=10,000 and 100,000 approach these limits. At Ω=1,000 the sampled peak local κ/k₀ is approximately 11,664 or 2,220 respectively, so this frequency is not fast relative to all local transition rates. The peak high-group tags are 1.297 and 0.912, substantially above their respective static mean tags 0.394 and 0.277. Fixed mean tags do not fix peak tags or real input power. A nonzero fast-limit mean can arise from the rate-weighted effective occupation even without population tracking of the individual oscillations. These diagnostics are in [the independent audit](../results/rf-waveform-structure.json).

See [the full screen CSV](../results/rf-asymmetric.csv) and [the refined cases and verification report](../results/rf-asymmetric.json). A physical test should characterize both fundamental and harmonic local phasors, waveform sign and time origin, actual accepted power and loss, and preregister the exchange, reflection-even, asymmetric and time-reversed controls. Use a randomized phase sequence, matched dummy and RF-off comparisons; no particular field identity is required by this test.


## 6. Power, loss and interpretation

An amplifier's delivered RF power and the plate stack's actual losses are not determined by the mean tag proxy. For a homogeneous linear lossy dielectric, with relative complex permittivity convention $`\epsilon_r^{\ast}=\epsilon_r'-i\epsilon_r''`$ and peak sinusoidal electric field, the dielectric-loss density is

```math
\overline q_{\rm diel}=\tfrac12\omega\epsilon_0\epsilon_r''|\widetilde E|^2.
```

Use measured power and loss in a heterogeneous stack; a separately specified conduction loss must not be counted again if included in $`\epsilon_r''`$. RF power, heating, material-state changes and fields at boundaries may differ greatly even when the proxy is held fixed. Dielectric dispersion and losses require characterization [1]. If the hypothesized force acts on a moving body, mechanical power is $`F U`$ at speed $`U`$; static force alone is not an efficiency measure. Measure the complete momentum and energy exchange, including possible outward electromagnetic flux, apparatus reaction, RF source and sustaining drive. This does not prescribe a particular missing field; it distinguishes evidence for the proposed coupling from alternative force sources.

In the static model $`\delta=0`$ gives the equilibrium stationary null. Under periodic electrical modulation, switching $`\delta`$ off does not make the whole system static or at equilibrium; RF is an external drive. The extra numerical check with $`\delta=0`$ and periodic quadrature modulation can still give finite-rate response in this local ansatz. This is not proof that RF realizes the missing carrier or replaces its drive. The stationary dissipation inequality in the core model does not extend to periodic operation. For actual occupation p(t), define J_a(t)=k_a^+(1-p)-k_a^-p. For positive rates and 0<p<1, the instantaneous Markov entropy-production rate in units of k_B is

```math
\sigma(t)=\sum_a J_a\ln\frac{k_a^+(1-p)}{k_a^-p}\ge0.
```

At thermal scale Θ, Θσ is the dissipation rate associated with this entropy production; it reduces to the stationary cycle expression only when the population is stationary. Under modulation the changing sector free energies and population entropy enter the work, heat and entropy accounting. Evaluate actual currents rather than substituting the instantaneous stationary current. No power budget is calculated by the waveform screen.

## 7. Experimental validation plan

These are qualification and discrimination tests for a suitably equipped professional laboratory, not construction instructions. No voltages, RF powers, or physical gap dimensions are specified because the field, local transfer function, and rates are uncalibrated. Cross-checks must include the complete apparatus, RF cabling, thermal response, and electrical isolation; do not infer net thrust from an internal component force.

| Concept / hypothesis | Proposed measurement | Comparison or rejection criterion |
|---|---|---|
| Local square-law coupling | Measure the actual local electric waveform and a response observable; separately estimate retained-charge profile and dispersion. Check DC, fundamental and second-harmonic response. | Reject the simple even-in-field tag if the harmonic relationships fail in an independently characterized regime. |
| Mean-state redistribution | Compare RF-on to a static preparation with independently matched mean tags and charge profiles. | A gain explained entirely by the changed mean state is not evidence of phase-dependent RF control. |
| Quasistatic symmetry | Use equivalent mirrored groups at equal mean tags and equal modulation amplitudes; test several relative phases sufficiently slowly for internal equilibration. | For reflection-even local waveforms or exchange-symmetric joint distributions the predicted mean is null; asymmetric waveform comparisons are separate. A reproducible resolved discrepancy rejects the assumed quasistatic model if symmetry and calibration hold. |
| Finite-rate directional control | Randomize relative phase, including $`\phi=0,\pm\pi/2,\pi`$, measure signed mean force, hold mean tags and environmental variables fixed. | Opposite phase sequences predict opposite signed mean force when means and waveforms are equal; zero and antiphase controls predict null. |
| Frequency-response turnover | Identify the relevant relaxation times independently. Sweep frequency relative to those measured rates with calibrated local fields and temperatures. | Confirm the predicted suppression at both limiting frequencies for the exchange-symmetric sample. Fit-free comparison to the frozen frequency curve is stronger than selecting a peak after the test. |
| Positive/negative gain in biased stack | Compare static and RF-modulated preparations with independently matched mean tags; test both moderate and strong imbalance. | Test the calculated sign and relative response using independently inferred model coefficients and uncertainty. No universal enhancement factor is predicted. |
| RF direct modulation of unknown field or drive | Seek independent evidence that the coupling or the channel rates change with RF after controlling electrical-state modulation. | Treat as a separate mechanism, not a fit to force alone. |
| Complete device reaction and power | Measure RF real input power, temperature, force on the complete isolated test assembly, emitted momentum and other couplings with suitable dummy controls. | Reject attribution to the proposed interaction if controls identify an alternative source. Do not turn a component-level force into a whole-device thrust claim. |

For the electrical-state measurement methodology, see the [core validation manual](validation.md) and the IEC space-charge calibration specification [4]. Preregister the input and output observables, predicted curves, uncertainty, and rejection criteria before unblinding. Compare phase and amplitude sweeps randomized in time, with RF-off and dummy comparisons and independent repeat measurements.

## 8. Reproduction and status

From the repository root, to reproduce the prior sinusoidal examples with Node.js installed:

    node scripts/reproduce_rf.mjs

The script regenerates [rf-control.json](../results/rf-control.json) (schema version 2; `matchedMeanTagProxy` replaces the misleading old `matchedEnergy` key), the three CSV tables and four computed SVG graphics. To generate into a separate directory without overwriting references, use `node scripts/reproduce_rf.mjs --output-dir PATH` and compare with `python scripts/verify_rf_reference.py PATH`. The pure JavaScript numerical calculations were executed in a V8 runtime and passed numerical checks: no-modulation match to static, quasistatic symmetric null, equal/antiphase nulls, phase reversal, convergence of selected finite responses, and reversal of the moderately biased stack. The finest selected nonzero responses differ from the preceding refinement by less than 0.2%. The original and expanded pure JavaScript computations were executed in V8; native Node execution and immutable-reference comparison are part of the release build workflow. Refer to the recorded native build status. To reproduce the independent Python harmonic-waveform extension without overwriting files, run `python scripts/reproduce_asymmetric_rf.py --output-dir PATH`; add `--verify` to compare the results against committed numeric references. There is no claimed formal peer review or experimental validation.

This document is a proposed RF-control supplement only. The core preprint and its optional mathematical supplements do not require this RF extension.

## References

1. R. G. Geyer and J. Krupka (2001), [Microwave Dielectric Property Measurements](https://www.nist.gov/publications/microwave-dielectric-property-measurements), NIST publication record. Independent background on anisotropy, dielectric dispersion, measurement and loss.
2. U. Basu, C. Maes and K. Netočný (2015), [How Statistical Forces Depend on the Thermodynamics and Kinetics of Driven Media](https://doi.org/10.1103/PhysRevLett.114.250601), *Physical Review Letters* 114, 250601. Motivation for considering channel activity and nonadditive driven statistical forces, not evidence of PT3.51.
3. S. Rahav, J. Horowitz and C. Jarzynski (2008), [Directed Flow in Nonadiabatic Stochastic Pumps](https://doi.org/10.1103/PhysRevLett.101.140602), *Physical Review Letters* 101, 140602. General background on directed response and no-pumping conditions in driven Markov systems; its specific theorem is not being applied as a proof of thrust here.
4. IEC TS 62758:2012, [Calibration of space charge measuring equipment based on the pulsed electro-acoustic (PEA) measurement principle](https://webstore.iec.ch/en/publication/7418). Measurement methodology reference, not evidence of a new interaction.
5. U. Seifert (2012), [Stochastic thermodynamics, fluctuation theorems and molecular machines](https://doi.org/10.1088/0034-4885/75/12/126001), *Reports on Progress in Physics* 75, 126001. Framework for thermodynamic accounting of stochastic dynamics.

