# Stark quenching and proposed dark particle 1151906

[PT3.51](../../README.md) · [Candidate analogs](#candidate-analogs) · [Inputs and analogs (CSV)](candidates.csv) · [Calculation](candidate.py) · [Microwave comparison](spectrum.md)

**Why consider this candidate?** An electric field could mix a long-lived state with a rapidly decaying one. If a particle decays before leaving the field, it may carry away momentum that it would otherwise return. The order of the fields then matters even for equal incident populations from opposite directions. Candidate 1151906 gives a concrete test of this possibility.

The particle, incident population and momentum transfer below are hypotheses. The ordinary systems in the [candidate list](#candidate-analogs) illustrate particular properties.

## 1. What the number identifies

The [eleven rows](candidates.csv) are parameter sets selected in exploratory screening of a polar doublet, a pair of nearby states of opposite parity. Their identifiers label calculations. The shortlist is an input to this study. We assign no discovery significance or probability ranking to it.

### Candidate analogs

All eleven configurations use the same two physical analogs. The [hydroxyl radical (OH)](https://arxiv.org/abs/physics/0608194) has a closely spaced pair of opposite-parity levels. In [metastable hydrogen (2S)](https://arxiv.org/pdf/physics/0210019), an electric field mixes the 2S and 2P states and speeds up decay.

For 1054689 and 1055689, the assumed total mass is four electron masses, approximately the mass of [dipositronium (Ps₂)](https://www.nature.com/articles/nature06094). This comparison concerns mass alone. A dash means no mass analog was assigned. None of these comparisons establishes composition, identity or a shared transition frequency.

| Candidate | Parity doublet | Stark quenching | Approximate mass analog |
|---|---|---|---|
| **1151906** | Hydroxyl radical (OH) | Metastable hydrogen (2S) | — |
| 1054689 | Hydroxyl radical (OH) | Metastable hydrogen (2S) | Dipositronium (Ps₂) |
| 1055689 | Hydroxyl radical (OH) | Metastable hydrogen (2S) | Dipositronium (Ps₂) |
| 1086440 | Hydroxyl radical (OH) | Metastable hydrogen (2S) | — |
| 1087431 | Hydroxyl radical (OH) | Metastable hydrogen (2S) | — |
| 1088491 | Hydroxyl radical (OH) | Metastable hydrogen (2S) | — |
| 1119173 | Hydroxyl radical (OH) | Metastable hydrogen (2S) | — |
| 1119208 | Hydroxyl radical (OH) | Metastable hydrogen (2S) | — |
| 1215459 | Hydroxyl radical (OH) | Metastable hydrogen (2S) | — |
| 1216485 | Hydroxyl radical (OH) | Metastable hydrogen (2S) | — |
| 1248227 | Hydroxyl radical (OH) | Metastable hydrogen (2S) | — |

### Inputs for 1151906

| Input | Meaning | 1151906 |
|---|---|---:|
| μ/mₑ | Reduced mass in electron masses | 3.807546021 |
| r | Characteristic length | 5.945570709 pm |
| η | Relative coupling to ordinary photons | 0.226380341 |
| s | Fractional splitting | 1.449740670 × 10⁻⁶ |

Assume two equal constituent masses and neglect binding corrections. Each constituent then has mass 2μ. Use a rotational energy scale B to prescribe a spectrum with a ground state at zero, a short-lived state b at 2B and a metastable state m at 2B + Δ.

```math
M=4\mu,\qquad B=\frac{\hbar^2}{2\mu r^2},\qquad
\Delta=sB,\qquad \nu_0=\frac{\Delta}{h}.
```

For a common transition length $`r/\sqrt{3}`$, assume independent hidden and ordinary dipole emission channels with the same available phase space. The electric field couples through the visible dipole. The two radiative rates add.

```math
d_0=\frac{er}{\sqrt3},\qquad d_{\rm vis}=\eta d_0,\qquad
d_{\rm rad}^2=(1+\eta^2)d_0^2.
```

```math
A(\epsilon)=\frac{d_{\rm rad}^2(\epsilon/\hbar)^3}{3\pi\epsilon_0\hbar c^3},
\qquad \Gamma_m=A(\Delta),\quad \Gamma_b=A(2B).
```

Here m decays to b and b decays to the ground state. We omit additional decay paths. A direct, faster loss from m could eliminate the long lifetime. The spectrum and matrix elements are prescribed. Neither the chemical identity nor the electron count follows from them. The parameter r gives no measured outer diameter.

| Calculated quantity | 1151906 |
|---|---:|
| Total mass M | 1.38738 × 10⁻²⁹ kg, or 7.78261 MeV/c² |
| Visible transition dipole | 1.24504 × 10⁻³¹ C m |
| Level separation Δ | 6.57493 × 10⁻²³ J |
| Nominal transition frequency | 99.228257 GHz |
| Nominal dipole lifetimes of m and b | 35.61 days and 1.172 ps |

The width of b is comparable to the gap between the states. A calculation that accounts for the full spectrum of b could change the 35.61-day lifetime and the [microwave prediction](spectrum.md).

## 2. Electric-field dependence

Take the zero of energy at the unperturbed real energy of m. For the field component E along the dipole, use the effective two-state Hamiltonian

```math
H_{\rm eff}=\begin{pmatrix}
-i\hbar\Gamma_m/2 & -d_{\rm vis}E\\
-d_{\rm vis}E & -\Delta-i\hbar\Gamma_b/2
\end{pmatrix}.
```

Write $`G=\Gamma_b-\Gamma_m`$, $`z=\Delta+i\hbar G/2`$ and $`x=d_{\rm vis}E`$. The pole shift continuous from m at zero field satisfies $`\Sigma(\Sigma+z)=x^2`$. In weak mixing,

```math
\Sigma=\frac{2x^2}{z+\sqrt{z^2+4x^2}}
\simeq\frac{x^2}{z}=U-\frac{i\hbar}{2}\Gamma_{\rm ind}.
```

```math
f=\frac{x^2}{\Delta^2+(\hbar G/2)^2},\qquad
U=\Delta f,\qquad \Gamma_{\rm ind}=G f.
```

The real shift slows an incident particle. The imaginary shift gives the additional decay rate. For 1151906 the half-width to gap ratio $`\hbar G/(2\Delta)=0.68431`$ makes the width term important. The program checks the approximation against the exact pole.

## 3. From survival to signed momentum

Assume a maintained external population of excited particles with total number density n. Two opposing streams of speed V each supply flux nV/2. Take a sequence of field values with residence times $`t_i`$. Assume the field changes adiabatically at entry, between intervals and at exit, with negligible loss during those changes. We neglect spontaneous loss during transit, reflection and further interactions after the first decay. The products and any radiation escape. An unquenched particle recovers its incident momentum on exit.

For a transmitted particle the speed, accumulated loss exponent and conditional loss probability in interval i are

```math
V_i=\sqrt{V^2-2U_i/M},\qquad
\alpha_i=\Gamma_{{\rm ind},i}t_i,\qquad P_i=1-e^{-\alpha_i}.
```

The model assigns the material the impulse accumulated up to that first loss. It assumes no further directed recoil on the material. The impulse magnitude is

```math
Q_i=M(V-V_i)=\frac{2U_i}{V+V_i}\simeq\frac{U_i}{V}.
```

The probability of reaching i depends on the direction of entry. Taking the first direction as positive, the impulse per incident pair and the signed pressure are

```math
I=\sum_i Q_i P_i\left[
e^{-\sum_{j<i}\alpha_j}-e^{-\sum_{j>i}\alpha_j}
\right],\qquad \Pi=\frac{nV}{2}I.
```

For two intervals this reduces to $`I=(Q_1-Q_2)P_1P_2`$. Reversing the order reverses the sign. A mirror-symmetric profile gives zero. At fixed times the weak-field, low-loss response scales as the sixth power of the common field amplitude.

A nonzero pressure requires an opposite momentum flux in the outgoing particles and radiation. If every loss ends in the ground state, the internal energy required to restore the incident population per unit time and area, before any recovery, is

```math
\frac{\dot E_{\rm exc}}{\mathcal A}
=nV\left(1-e^{-\sum_i\alpha_i}\right)(2B+\Delta).
```

For 1151906 the cost per replacement is about 566 eV. The microwave separation accounts for only a small part of that energy. A sustained source and the fate of the much higher energy decay products remain open questions.

## 4. Direct comparison with the PT3.51 profiles

Use the dimensionless fields from [§6.2 of the theory](../../docs/theory.md#62-interior-response-and-a-matched-electrical-control). Write $`E_i=a_i E_0`$ and take equal times t. To leading order in slowing, $`Q_i=q a_i^2`$ and $`\alpha_i=k a_i^2`$, where $`q=U(E_0)/V`$ and $`k=t\Gamma_{\rm ind}(E_0)`$. The identical end intervals cancel in the paired sum, leaving the common survival factor $`e^{-9k}`$ for the interior of A and B.

```math
I_A=-3q e^{-9k}(1-e^{-2k})(1-e^{-4k}),\qquad
I_B=-I_A,\qquad I_C=0.
```

Use synthetic scales of 1 MV/m for E₀, 1 ns for t and 220 km/s for V. They give $`q=7.299\times10^{-34}`$ kg m/s and $`k=0.00208387`$. The largest mixing amplitude is 0.00469. All profiles lose 4.88% of the incident population.

| Profile | Field multipliers in order | Signed pressure divided by n (J) |
|---|---|---:|
| A | −3, −1, −1, 2, 3 | −8.161 × 10⁻³³ |
| B | −3, −2, 1, 1, 3 | +8.161 × 10⁻³³ |
| C | −3, −√3, 0, √3, 3 | 0 |

**Where the models differ.** The profiles exhibit mirror reversal and the symmetric null. In the stated convention the PT3.51 numerical example gives positive A and negative B. This calculation gives the opposite signs. An independent prediction of the coupling sign would distinguish them.

The [stationary PT3.51 force](../../docs/missing-field.md) depends on two independently varying quantities through $`-\oint p\,dw`$. A single local scalar retracing the same curve gives zero there. Here U and the induced loss rate are proportional. Directional memory comes from the surviving population along each path. A full identification would require a derivation of the tensor response, independent transition controls, source and momentum balance. No measured density or absolute force follows from these inputs.

## Reproduce

Run this command from the repository root with Python 3.9 or later. It prints the analogs and spectrum parameters for all eleven candidates and checks the pole and three profile predictions for 1151906.

```sh
python -B supplements/stark/candidate.py
```

The [separate astronomical test](spectrum.md) uses the predicted ordinary emission rate for 1151906. The other ten configurations have different spectra.
