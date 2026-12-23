# Mathematical supplement — illustrative orientational partition

**Brad Hammerstron** · Independent researcher · PT3.51 mathematical supplement

This document preserves the conditional rotor calculation as a mathematical example of how a cubic invariant with a linked fifth-order correction can arise. It makes no claim about the existence of orientable particles, a physical rotor mechanism, or the source of the PT3.51 interaction. The [main theory](../../docs/theory.md) uses its own effective gap law; none of the supplement's parameters or assumptions is required by it. A [compiled PDF](../../pdfs/Buhler-PT3.51-Supplement-A.pdf) and [standalone LaTeX source](partition.tex) are available.

## 1. Illustrative orientational partition

Define two sectors $`s=\pm1`$ with a rapidly equilibrating continuous orientation $`\mathbf n`$ (unit vector) and coupling energy

```math
U_s(\mathbf n,H)=-s\Theta\lambda\,\mathbf n^\mathsf TH\mathbf n.
```

This is an illustrative mathematical energy function, not an identified or proposed physical interaction. Set $`Z_s=\langle e^{s\lambda\mathbf n^\mathsf TH\mathbf n}\rangle_{\mathbf n\in S^2}`$ and $`w=\ln(Z_+/Z_-)`$. Use the isotropic orientation measure. Direct angular expansion gives

```math
\boxed{w=\frac{8\lambda^3}{105}v\left[1-\frac4{55}\lambda^2u+O((|\lambda|\|H\|)^4)\right].}
```

Thus the cubic gap $`Gv`$ is no longer independently assumed inside this particular rotor construction; $`G_0=8\lambda^3/105`$. The fifth-order term is a definite correction linked to the same coupling, not a freely fitted coefficient. The factorized asymptotic notation applies in the weak field for nonzero $`v`$ and extends continuously by polynomial symmetry. For $`v=0`$ a planar traceless spectrum $`(-h,0,h)`$ gives exactly $`w=0`$ at matched signs for all finite couplings. Rotating $`H`$ while keeping its eigenvalues fixed preserves $`w`$.

![Classical microscopic correction improves the weak-field approximation](figures/rotor.svg)

For illustrative eigenvalues $`(-0.8,-0.4,1.2)`$ and $`\lambda=0.4`$, the cubic approximation's relative error is 1.30449%; fifth order gives 0.01578% compared with the converged partition series. This is a numerical demonstration of internal mathematical accuracy, not of physical coupling.

A conditional **parameter-consistency identity** follows:

```math
-\left.\partial_u\ln|w/v|\right|_{\text{weak},\,v\ne0}=\frac4{55}\left(\frac{105|G_0|}{8}\right)^{2/3}.
```

For this mathematical example, specify $`G_0=\lim_{H\to0}w/v`$ and compare the slope at independently varied $`u`$ and $`v`$. The relation requires opposite matched couplings, an isotropic rotor, and controlled temperature. It does not hold for an arbitrary two-state medium. Failure of the conditional identity under its exact assumptions would invalidate this particular calculation or its separately specified realization, not the main effective model. A tensor alignment measurement provides a further cross-check: $`\langle nn^\mathsf T-I/3\rangle_s\simeq s C H`$, $`C=2\lambda/15`$, so $`G_0=225C^3/7`$.

For this illustration, the full mathematical $`w`$ can be substituted for $`Gv`$ to compare two gap functions while maintaining the same population gate. This substitution identifies no physical carrier and is not part of the main model's constitutive assumptions.

## 2. Exact derivation and series

For uniformly distributed unit vector $`n`$ in three dimensions, its squared components have the Dirichlet distribution with three parameters $`1/2`$. This follows, for example, from normalizing three independent zero-mean equal-variance Gaussian components. Diagonalize $`H`$ with eigenvalues $`h_i`$ and use the multinomial expansion of $`q=n^\mathsf THn=\sum_i h_i n_i^2`$. The exact normalized moments obey

```math
\sum_{k\ge0}\frac{(3/2)_k}{k!}\langle q^k\rangle t^k=\prod_i(1-h_it)^{-1/2}=(1-ut^2-vt^3)^{-1/2}.
```

Here $`(a)_k`$ is the rising factorial; this generating series is valid in a neighborhood of zero. Expanding or differentiating the right side gives

```math
\langle q\rangle=0,\quad \mu_2=4u/15,\quad \mu_3=8v/35,\quad \mu_5=64uv/231.
```

The canonical partition functions are $`Z_\pm=\langle e^{\pm\lambda q}\rangle`$. If $`\kappa_k`$ are the cumulants of $`q`$, then $`\ln Z_\pm=\sum_k(\pm\lambda)^k\kappa_k/k!`$. Only odd terms survive their difference. Since $`\kappa_3=\mu_3`$ and $`\kappa_5=\mu_5-10\mu_3\mu_2`$,

```math
w=\lambda^3\mu_3/3+\lambda^5(\mu_5-10\mu_3\mu_2)/60+O(\lambda^7).
```

Substitution gives $`w=(8\lambda^3/105)v[1-(4/55)\lambda^2u+\cdots]`$. The leading coefficient and the next term are linked. The exact partition ratio is computed in code without relying on this truncated expansion: if $`c_n`$ is the coefficient of $`t^n`$ on the generating-function right side, then

```math
c_0=1,\ c_1=0,\quad nc_n=u(n-1)c_{n-2}+v(n-3/2)c_{n-3},
```

with absent negative-index terms zero. Compute $`Z_\pm=\sum_n c_n(\pm\lambda)^n/(3/2)_n`$ and compare series orders. The full partition functions can alternatively be checked with independent angular quadrature.

For a planar spectrum $`(-h,0,h)`$ a rotation exchanging opposite eigendirections sends $`q\to-q`$, preserving the measure; $`Z_+=Z_-`$ exactly. For weak alignment,

```math
\langle n_in_j-\delta_{ij}/3\rangle_s=s\lambda\langle n_in_j n_kn_l\rangle_0 H_{kl}+O(\lambda^2\|H\|^2)=s(2\lambda/15)H_{ij}+\cdots.
```

The isotropic fourth moment is $`(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/15`$. Thus $`C=2\lambda/15`$ gives $`G_0=225C^3/7`$. Taking the weak-field log derivative of $`|w/v|`$ at fixed small nonzero $`v`$ gives the independent slope in Section 1. At a given nonzero $`v`$, one must choose real spectra inside $`27v^2\le4u^3`$; a joint weak-limit extrapolation is necessary.

## 3. Numerical checks and reproduction

The previously calculated example uses the same matched profile geometry and normalized parameters as the main paper. With $`\lambda=(105/8)^{1/3}`$ chosen solely to set the leading coefficient $`G_0=1`$, the exact partition-gap substitution gives A/B approximately $`\pm1.94745\times10^{-5}`$; C remains zero. The main cubic profile prediction remains $`\pm2.01432\times10^{-5}`$. This compares mathematically specified functions, not physical models identified with matter.

In the weak-amplitude two-site calculation, a fifth-order correction to $`w`$ can contribute at $`A_0^7`$; do not extend the original cubic-model truncation error to this modified gap.

From the repository root run:

    python supplements/rotor/reproduce_rotor.py

The script imports the main model's shared integration and plotting utilities but runs the orientational-partition examples and checks separately. It regenerates [partition expansion data](results/rotor_expansion.csv), [verification results](results/verification.json), and the [figure](figures/rotor.svg). The 24th-order reference is checked against order 30; relative errors, mirror/null checks and all parameters are synthetic mathematics.

The following protocol is retained only as an example of how the mathematical assumptions could be checked if a reader independently proposed a physical realization with precisely that structure. It is not a requirement for PT3.51 nor a proposed mechanism for the unidentified interaction.

## 4. Conditional test protocol for a separately specified realization

1. Choose a directly measurable candidate for the orientation and two oppositely coupled sectors. Verify the conditional equilibrium approximation by measuring their intrasection relaxation separately from inter-sector mixing.
2. Independently vary the eigenvalues of the calibrated $`H`$ while maintaining realizable traceless spectra; sample both signs of $`v`$ and at least several independent $`u`$ values. Include matched spectra $`(-h,0,h)`$ and a common rotation control.
3. With the drive off, measure equilibrium populations across the two sectors or measure their free-energy difference by a calibrated spectroscopic method. Obtain $`w=\log[p/(1-p)]`$ at equilibrium after subtracting any independently measured field-independent sector offset. A level splitting alone must be appropriately thermally averaged before it is equated with $`w`$.
4. Fit the weak-limit slope $`G_0=w/v`$ only to these population data. Freeze it and compute $`\lambda=(105G_0/8)^{1/3}`$ using its signed real cube root. Predict the fifth-order coefficient and the independent alignment $`C=2\lambda/15`$; do not fit them separately to force.
5. Hold out higher-amplitude, weak-field data within the series range and a set of matched-u/opposite-v contrasts. Compare the measured slope of $`\ln|w/v|`$ against the prediction $`-4\lambda^2/55`$. Also compare the exact orientational partition at finite amplitude, calculated independently from sphere quadrature.

**Expected:** planar-spectrum null, odd response under genuine $`H\to-H`$, common-rotation invariance in isotropic surroundings, linked cubic/fifth-order coefficient. A reproducible departure outside uncertainty rejects this rotor model if its thermal and symmetry assumptions were verified. If the material has another splitting or anisotropy, specify and separately test a modified model rather than retroactively relaxing the original.

