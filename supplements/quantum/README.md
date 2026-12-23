# Mathematical supplement — illustrative quantum rank-two operator

**Brad Hammerstron** · Independent researcher · PT3.51 mathematical supplement

This document preserves the spin-operator calculation as an illustrative mathematical derivation of a cubic invariant, selection rules and exact nulls under specified assumptions. The [main theory](../../docs/theory.md) does not depend on the spin representation, Hamiltonian or coefficients defined here. This calculation is not a proposed physical explanation, a quantum field theory, or an identification of the unknown field or force. A [compiled PDF](../../pdfs/Buhler-PT3.51-Supplement-B.pdf) and [standalone LaTeX source](rank_two.tex) are available.

## 1. Illustrative rank-two operator

Consider two mathematical sectors defined by identical spin-$`j`$ manifolds with dimensionless generators $`J_k`$ and coupling $`K_j=H_{kl}\{J_k,J_l\}/2`$. The restricted Hamiltonian is $`U_s=-s\Theta\lambda K_j`$; the conditional partition is $`Z_s=\mathrm{Tr}e^{s\lambda K_j}/(2j+1)`$. No other splitting or anisotropy is included, and conditional thermal mixing is assumed.

Let $`Q=j(j+1)`$. Normalized trace moments are

```math
\langle K_j^2\rangle=\frac{Q(4Q-3)}{15}u,\qquad
\langle K_j^3\rangle=\frac{Q(4Q-3)(4Q-15)}{70}v.
```

Therefore

```math
w=G_jv+O(\|\lambda K_j\|^5),\qquad G_j=\frac{\lambda^3Q(4Q-3)(4Q-15)}{210}.
```

Equivalently the remainder is fifth order in the matrix coupling $`\lambda K_j`$ for fixed $`j`$. The sign refers to the fixed plus/minus sector convention, not an intrinsic thrust direction.

| Spin $`j`$ | Matched-sector result ($`\lambda>0`$) |
|---|---|
| 0, 1/2 | Rank-two interaction absent |
| 1 | $`G_1=-\lambda^3/3`$ |
| 3/2 | $`K_j^2=3uI`$; $`w=0`$ exactly, not only to cubic order |
| 2 and greater | Positive cubic coefficient |

![Quantum trace-derived coefficient](figures/spin.svg)

For unequal positive strengths $`\lambda_+,\lambda_-`$, with $`Z_+=\mathrm{Tr}e^{\lambda_+K}/(2j+1)`$ and $`Z_-=\mathrm{Tr}e^{-\lambda_-K}/(2j+1)`$,

```math
w=(\lambda_+^2-\lambda_-^2)\langle K^2\rangle/2+(\lambda_+^3+\lambda_-^3)\langle K^3\rangle/6+O(\|H\|^4).
```

At spin 3/2 unequal strengths give a function of $`u`$ alone, still giving zero closed quasistatic force for the $`u`$-only gate. For general spin, the odd contrast $`[w(H)-w(-H)]/2`$ suppresses the even contribution; it must be performed by genuinely reversing the calibrated tensor, not merely flipping voltage. Atomic tensor polarizabilities provide independent examples of measurable rank-two responses ([Mitroy et al., 2010](https://doi.org/10.1088/0953-4075/43/20/202001)); the citation supplies background rather than evidence for this hypothesis.

These are identities for the stipulated operator, not evidence of a field with this operator. This calculation supplies no physical carrier, coupling to prepared matter, or transition/drive mechanism. It is not required by PT3.51.

## 2. Trace derivation and exact identities

In a pure spin-$`j`$ representation set $`Q=j(j+1)`$ and $`K=\sum H_{kl}\{J_k,J_l\}/2`$. For diagonal traceless $`H`$, scalar traces of $`K^2,K^3`$ are rotationally invariant homogeneous polynomials of degree two and three, respectively. Those degrees admit only $`u`$ and $`v`$, so evaluate on $`H=\mathrm{diag}(-a,-a,2a)`$. Then $`K=a(3J_z^2-Q)`$, $`u=3a^2`$, $`v=2a^3`$. For $`m=-j,\dots,j`$,

```math
\langle m^2\rangle=Q/3,\quad\langle m^4\rangle=Q(3Q-1)/15,\quad
\langle m^6\rangle=Q(3Q^2-3Q+1)/21.
```

Expanding $`K^2`$ and $`K^3`$ using these exact sums yields the trace moments in Section 1. The first moment vanishes. Expansion of $`\ln Z_+-\ln Z_-`$ for equal opposite couplings gives the coefficient $`G_j=\lambda^3Q(4Q-3)(4Q-15)/210`$. At spin 1, the vector representation gives $`K=-H`$ up to basis transformation, so $`G_1=-\lambda^3/3`$. At 0 or 1/2 the rank-two operator is zero.

At spin 3/2, time reversal commutes with the even-spin tensor and implies twofold Kramers degeneracy. A traceless four-dimensional $`K`$ then has spectrum $`\{a_{\ast},a_{\ast},-a_{\ast},-a_{\ast}\}`$; from $`\langle K^2\rangle=3u`$ we obtain $`a_{\ast}=\sqrt{3u}`$. Hence $`K^2=3uI`$ and $`Z_+=Z_-=\cosh(\lambda\sqrt{3u})`$ for matched signs. For unequal strengths, $`w=\ln\cosh(\lambda_+\sqrt{3u})-\ln\cosh(\lambda_-\sqrt{3u})`$ is still a function of $`u`$ alone. For the specified $`u`$ gate its closed integral is zero even though the populations are not generally equal.

For unequal strengths in general, use the even second and odd third cumulant in each log partition, obtaining

```math
w=\tfrac12(\lambda_+^2-\lambda_-^2)\langle K^2\rangle+\tfrac16(\lambda_+^3+\lambda_-^3)\langle K^3\rangle+O(\|H\|^4).
```

Reversing an independently measured tensor $`H\to-H`$ and subtracting log odds removes all even components. DC voltage reversal need not accomplish that tensor reversal. For spin $`j\ge2`$ and matched $`\lambda>0`$ the coefficient is positive; selection rules are scoped to the pure rank-two interaction with no additional fields or splittings.

The program constructs $`J_+`$ and $`J_-`$ explicitly, then $`J_x,J_y`$ and $`J_z`$, and multiplies their matrices to check the trace formulas for $`j=0,1/2,1,3/2,2,5/2,3`$. It also checks $`K^2=3uI`$ for spin 3/2. These are direct matrix checks, not a physical spin identification.

## 3. Numerical checks and reproduction

The original synthetic example uses the trace-free spectrum $`(-0.8,-0.4,1.2)`$ and $`j=0,1/2,1,3/2,2,5/2,3`$. The script builds the spin matrices explicitly, verifies the analytic second and third moments, and checks the exact squared-matrix and opposite-partition identities for $`j=3/2`$. The coefficient plotted is $`G_j/\lambda^3`$; it is a dimensionless mathematical coefficient, not a predicted or measured absolute force.

From the repository root run:

    python supplements/quantum/reproduce_quantum.py

The script shares only the main program's output and assertion utilities. It regenerates [trace data](results/spin.csv), [verification results](results/verification.json) and the [figure](figures/spin.svg). The numerical example does not identify a physical spin sector.

The protocol below is retained only to show how the operator-specific assumptions could be tested if a reader independently proposed a realization having precisely that structure. It is not part of the main theory's validation requirements.

## 4. Conditional test protocol for an independently proposed realization

1. Independently identify spin-$`j`$ sectors and calibrate the complete Hamiltonian, including unwanted fields, baseline splittings, possible mixed manifolds and temperature. Verify the rank-two operator $`H_{kl}\{J_k,J_l\}/2`$ and equal-opposite couplings using spectroscopy.
2. Select independently realizable positive- and negative-$`v`$ tensors at matched $`u`$. Measure the thermal sector log odds under drive-off conditions. Control or subtract measured baseline energy differences without fitting force.
3. For each independently characterized spin, compare the extracted cubic coefficient to $`G_j`$. For pure spin 3/2, independently check the predicted two doublets and $`K^2=3uI`$; matched sectors must give zero $`w`$.
4. If strengths differ, measure both $`\lambda_\pm`$ separately. Form the odd log-odds contrast at actual $`H`$ and $`-H`$, holding temperature and all other parameters fixed; compare to the cubic coefficient calculated from those strengths.
5. Establish whether there are actual closed driven transitions between those sectors. Separate spectral lines or different decay rates of unrelated states do not establish a driven two-channel population.

**Expected:** the specified matched spin-zero and spin-half rank-two operators vanish, spin one has the declared negative cubic coefficient, spin 3/2 has the exact null, higher spins have the calculated coefficients. Other splittings can break the restricted predictions; their presence means the ideal branch is not the appropriate physical implementation, not that the null is disproved universally.

## Reference

Mitroy, J., Safronova, M. S., and Clark, C. W. (2010). [Theory and applications of atomic and ionic polarizabilities](https://doi.org/10.1088/0953-4075/43/20/202001). *Journal of Physics B: Atomic, Molecular and Optical Physics*, 43, 202001. [Open manuscript](https://arxiv.org/abs/1004.3567). Also listed in the [complete repository bibliography](../../docs/references.md).

