# Mathematical derivations and verification notes

This appendix uses the sign and unit conventions in [the theory paper](theory.md). Its proofs are conditional on the explicitly stated models. They do not prove that the interaction exists in nature.

## 1. Planar electrostatics and the matched-profile construction

1. In a planar, uniform linear dielectric with explicit trapped charge, $`dE/dz=\rho_t/\epsilon`$. Integration gives $`E(z)=E_L+\epsilon^{-1}\int_0^z\rho_t(s)ds`$.
2. Average over the thickness using the imposed voltage $`V`$. Exchanging order of integration gives

```math
V=dE_L+\frac1\epsilon\int_0^d(d-s)\rho_t(s)ds.
```

3. Divide by $`dE_{\ast}`$ and write the two moments $`S,M`$ as in the paper. Since $`(1-s/d)=1/2-(s/d-1/2)`$, $`E_L/E_{\ast}=x+M-S/2`$. Add the integrated field jump $`S`$ to obtain $`E_R/E_{\ast}=x+M+S/2`$.
4. For equal intervals a field jump equals integrated sheet charge divided by $`\epsilon`$; subtracting the mean field sets the zero-voltage condition. Given sheet jumps $`(2,0,3,1)`$ we start from $`(0,2,2,5,6)`$ and subtract mean 3 to obtain $`(-3,-1,-1,2,3)`$. Apply the same calculation to the complementary jumps $`(1,3,0,2)`$ and the symmetric construction $`(3-\sqrt3,\sqrt3,\sqrt3,3-\sqrt3)`$.
5. Direct multiplication yields equal squared field sums of 24. For equal interval thickness $`\Delta z`$, stored field energy per area is $`\epsilon\Delta z\sum_i E_i^2/2`$. Boundary fields and outer boundary conditions agree exactly. The fields of B satisfy $`E_B(z)=-E_A(d-z)`$ at zero bias, so the **squared** local fields are spatial mirrors. The squared field of C is symmetric at zero bias.

In the ideal capacitor alone, summing all internal material and electrode forces or integrating Maxwell stress on a closed exterior surface yields no static self-force without a difference in exterior stress. This is an independent conventional constraint, not part of the hypothetical external force term.

## 2. Tensor invariants

Write $`a_i=A_0\nu_i e^{-|z-z_i|/\ell}`$ and let $`R e^{2i\bar\psi}=\sum_i a_ie^{2i\psi_i}`$. In a rotated transverse basis with axes $`\bar\psi`$, the sum of the $`D_i`$ terms is diagonal with entries $`(R/\sqrt2,-R/\sqrt2,0)`$. Adding the $`P`$ term gives eigenvalues

```math
h_1=R/\sqrt2-Y/\sqrt6,\quad h_2=-R/\sqrt2-Y/\sqrt6,\quad h_3=2Y/\sqrt6.
```

Their sum is zero. Squaring and summing gives $`u=(R^2+Y^2)/2`$. Their product equals the cubic trace divided by three and gives $`v=Y(Y^2-3R^2)/(3\sqrt6)`$. The characteristic polynomial is $`h^3-uh-v`$. Its discriminant is $`4u^3-27v^2\ge0`$ because all eigenvalues are real. This fixes the allowed invariant region.

This derivation shows why a common transverse rotation leaves both invariants fixed and why only doubled relative axis angles appear. The material ansatz itself remains a postulate.

### 2.1 Weight normalization and resolution

For a fixed physical site with weight $`\nu_i`$, a replacement by co-located subelements with identical tag and axes and weights $`\nu_{ij}`$ satisfying $`\sum_j\nu_{ij}=\nu_i`$ leaves every term of $`H(z)`$ unchanged by linearity. All subsequent nonlinear invariants, populations and forces are therefore unchanged. This is a distinct test from convergence of the spatial force integral.

In a continuous interval with an integrable, nonnegative site-weight density $`n_s`$, choose cell weights $`\nu_i=\int_{C_i}n_s(z')dz'`$. With a vanishing maximum cell diameter and a continuous response profile (or piecewise-continuous profiles with cells split at their discontinuities), the weighted sum converges to the integral

```math
H(z)=A_0\int n_s(z')K(z-z')\left[D(z')+t(z')P\right]dz'.
```

For the bounded continuous exponential kernel, this is the ordinary weighted Riemann-sum limit for a fixed physical response density. The nonlinear maps $`u,v,w,p`$ are continuous on any bounded finite response interval. Force convergence additionally requires convergence of the spatial integration, including the endpoints and kernel derivative at the site locations; an independent numerical test is supplied below. Equal unit weights are appropriate for the original finite set of distinct model sites, not for arbitrary mesh refinement.

The overall normalization is not separately identifiable from the model force: replacing $`A_0,G,\beta`$ by $`cA_0,G/c^3,\beta/c^2`$ gives $`u\mapsto c^2u`$ and $`v\mapsto c^3v`$, so $`w`$, $`\beta u`$, all rates and the full loop integral are unchanged. This is an exact parameter equivalence within the ansatz for $`c>0`$. Calibration must fix the reference tensor scale or use the identifiable combinations; the analogous freedoms in site weight and reference electric field are described in the theory.

## 3. Stationary probability and thermodynamic drive

Set $`A_+=k_+^++k_-^+`$ and $`A_-=k_+^-+k_-^-`$. The linear master equation is $`\dot p=A_+-(A_++A_-)p`$. At fixed $`H`$ it has a single stationary value $`p_{\ast}=A_+/(A_++A_-)`$ and

```math
p(t)=p_{\ast}+[p(0)-p_{\ast}]e^{-t(A_++A_-)}.
```

Substituting the assumed rates,

```math
\frac{p_{\ast}}{1-p_{\ast}}=e^w\frac{\cosh(\beta u+\delta)}{\cosh(\beta u-\delta)}.
```

Use $`\cosh(x\pm y)=\cosh x\cosh y(1\pm\tanh x\tanh y)`$ to obtain $`b(u)=2\mathrm{atanh}[\tanh(\beta u)\tanh\delta]`$; hence $`p_{\ast}=\mathrm{logistic}(w+b)`$.

The product of forward rates around the + forward / − backward cycle divided by the reverse product is $`\exp(4\delta)`$; its dimensionless affinity is $`4\delta`$. Conservation of population gives $`J_+=-J_-`$. Direct substitution gives $`J_+=(k_+^+ k_-^- - k_+^- k_-^+)/(A_++A_-)=2k_0^2\sinh(2\delta)/(A_++A_-)`$. With local detailed balance, entropy production in units of $`k_B`$ per center per second is $`4\delta J_+\ge0`$. At a canonical common thermal temperature the corresponding dissipation is $`\Theta 4\delta J_+`$. Other reservoirs or temperatures need an explicit thermodynamic interpretation rather than this single-temperature expression.

The form is a concrete two-channel realization, informed by independent work on nonequilibrium statistical forces and stochastic thermodynamics [1–3]. The existence of these rate channels for a particular material or carrier is not derived. At $`H=0`$, the sum of the four rates is $`4k_0\cosh\delta`$. Direct substitution gives $`J_+^{(0)}=k_0\sinh\delta`$ and, for the thermal interpretation,

```math
q_0=4\Theta\delta k_0\sinh\delta.
```

This is positive for a nonzero drive; total thermal dissipation would diverge if the uniform population and drive were taken literally throughout infinite space. For the same stationary rate model and fixed $`k_0,\delta,\Theta`$, let $`\xi=\beta u`$. The rate sum is

```math
\begin{aligned}
\kappa&=2k_0[e^{w/2}\cosh(\xi+\delta)+e^{-w/2}\cosh(\xi-\delta)]\\
&\geq 4k_0\sqrt{\cosh^2\delta+\sinh^2\xi}
\geq4k_0\cosh\delta.
\end{aligned}
```

The first inequality is arithmetic-geometric mean, using $`\cosh(\xi+\delta)\cosh(\xi-\delta)=\cosh^2\delta+\sinh^2\xi`$. Since $`\delta\sinh(2\delta)\geq0`$, the stationary dissipated power satisfies

```math
0\leq q(H)=\frac{8\Theta\delta k_0^2\sinh(2\delta)}{\kappa}\leq q_0.
```

The localized stationary source-induced excess $`q(H)-q_0`$ is therefore nonpositive in this branch, and tends to zero away from the exponentially localized source. This reduction is not recoverable energy: total modeled dissipation remains nonnegative and the active drive still needs finite-volume or explicit background accounting. The spatially integrated excess is a power $`\Delta\dot Q`$, not an energy. Different rate laws or time-dependent populations need not obey this stationary bound. See [theory Section 10.1](theory.md#101-finite-interaction-region-and-background-power).

### 3.1 Nonstationary lag and entropy-production identity

Define the instantaneous target and total rate as $`p_{\ast}=A_+/(A_++A_-)`$ and $`\kappa=A_++A_-`$. With $`e=p-p_{\ast}`$ along the local evolution, the master equation gives $`\dot e=-\kappa e-\dot p_{\ast}`$. Its integrating-factor solution is

```math
e(t)=e(t_0)e^{-\int_{t_0}^t\kappa(s)ds}
-\int_{t_0}^t e^{-\int_b^t\kappa(s)ds}\,\dot p_{\ast}(b)\,db.
```

If $`M=\sup_{t_0\leq b\leq t}|\dot p_{\ast}(b)|/\kappa(b)`$ is finite, the second integral's magnitude is at most

```math
M\int_{t_0}^t e^{-\int_b^t\kappa(s)ds}\kappa(b)db
=M(1-e^{-\int_{t_0}^t\kappa(s)ds}).
```

This gives an explicit local absolute-population-error criterion for the quasistatic limit, rather than relying only on the range or a nominal modulation rate. For the force difference in the same geometry and force normalization, use $`|\mathcal F-\mathcal F_{\rm qs}|\leq\sup_z|e|\int|\partial_z w|dz`$. The variable $`b`$ in the time integral is an integration variable, distinct from the gate function $`b(u)`$.

For positive rates and an interior occupation $`0<p<1`$, define $`x_a=k_a^+(1-p)`$, $`y_a=k_a^-p`$. The entropy-production rate divided by Boltzmann's constant in the thermal local-detailed-balance branch is

```math
\sigma=\sum_a(x_a-y_a)\ln(x_a/y_a)\geq0.
```

This follows termwise because the logarithm is monotone. Substituting $`J_a=x_a-y_a`$ and the channel log-ratio into the expression, and differentiating $`-p\ln p-(1-p)\ln(1-p)`$, yields the population-entropy derivative plus $`\sum_aJ_a(w+2a\delta)`$. At stationarity it gives $`\sigma=4\delta J_+`$; in a nonstationary RF-driven model use actual instantaneous currents, not the stationary expression. If driven periodically, the population entropy has zero integrated change over one periodic state, but the modulation can still supply work. The identity concerns the stipulated Markov process; a complete thermodynamic model needs the other degrees of freedom, drive and changing sector free energies.

## 4. Statistical-force sign, exact nulls, and bounds

For a slowly translated source at coordinate $`X`$ and a bath coordinate $`x`$, $`z=x-X`$ and $`\partial_X=-\partial_z`$. The generalized force on the source from one center in sector $`s`$ is $`-\partial_X U_s=-\Theta\partial_z\ln Z_s`$. Weight this by the stationary populations $`p`$ and $`1-p`$. This derives the assumed conditional generalized force, not an identity guaranteeing that every drive or source coupling has no additional contribution. Under uniform density and equal exterior endpoints:

```math
F=-\rho_{\rm ext}\Theta A\int \partial_z\ln Z_-\,dz
-\rho_{\rm ext}\Theta A\int p\,dw,
```

where the first term vanishes. For a finite source the profile starts and ends at $`H=0`$, so the second integral is a closed spatial path. There is no assumption that the source has traversed a mechanical cycle.

The exact gradient identities are

```math
dp=p(1-p)(dw+b'(u)du),
```

```math
d(p\,dw)=p(1-p)b'(u)du\wedge dw,
```

```math
d\ln(1+e^{w+b})=p(dw+db).
```

Thus $`\oint p\,dw=-\oint p\,db`$. If the drive or activity gate vanishes, $`b`$ is constant and both integrals vanish. If $`w=w(u)`$ only, $`p`$ also depends only on $`u`$ and the path integral of a single-valued function vanishes. A path followed and then retraced always has zero integral regardless of the gate.

Since $`0\le p\le1`$ and $`\oint db=0`$, subtract 1/2 from $`p`$ to establish the general dimensionless bound $`|\mathcal F|\le\frac12\mathrm{TV}(b)`$, where TV is total variation along the path. For a simple once-traversed loop in $`(b,w)`$, apply Stokes and integrate $`p(1-p)`$ over $`w`$, which integrates to at most 1 at fixed $`b`$. Then $`|\mathcal F|\le\max b-\min b\le2|\delta|`$ for $`u\ge0`$ and fixed $`\beta,\delta`$. This simple-loop bound is not a general multiple-winding bound.

Under a complete mirror $`H(z)\mapsto H(-z)`$, the oriented path reverses, yielding $`\mathcal F_{\rm mirror}=-\mathcal F`$. For common rotations $`H\mapsto RHR^\mathsf T`$, the invariants are identical. Voltage reversal alone need not be a mirror. These statements assume the bath, density, supports, and gate transform as specified.

## 5. Weak-amplitude two-site expression

Take equal transverse axes, unit site weights, $`a=A_0e^{-|z-z_1|/\ell}`$, $`c=A_0e^{-|z-z_2|/\ell}`$, $`R=a+c`$, $`Y=t_1a+t_2c`$. Then $`u=(R^2+Y^2)/2`$ is homogeneous of degree 2 in $`(a,c)`$ and $`v=Y(Y^2-3R^2)/(3\sqrt6)`$ is of degree 3. The leading $`w=Gv`$ model has

```math
b=2\beta u\tanh\delta+O(u^3),\qquad p=1/2+(Gv+b)/4+O((Gv+b)^3).
```

The constant term and the term proportional to $`v`$ are exact differentials around the loop. Consequently

```math
\mathcal F=-\frac{G\beta\tanh\delta}{2}\oint u\,dv+O(A_0^9)
```

for fixed finite tags and fixed gate parameters as $`A_0\to0`$.

To evaluate $`\oint u\,dv`$ without numerical quadrature, translate positions to $`z_1=0,z_2=s`$ and set $`q=e^{-s/\ell}`$. Expand $`u=\sum_{i+j=2}U_{ij}a^ic^j`$ and $`v=\sum_{k+l=3}V_{kl}a^kc^l`$ from the polynomials above.

* On the left tail $`c=qa`$, $`u\propto a^2`$, $`v\propto a^3`$; the contribution is $`3u(0)v(0)/5`$.
* On the right tail $`a=qc`$, the contribution is $`-3u(s)v(s)/5`$.
* On the interval between sites, $`a=A_0e^{-z/\ell}`$, $`c=A_0qe^{z/\ell}`$, and $`dv/dz=\sum(l-k)V_{kl}a^kc^l/\ell`$.
* Each middle term in $`\int u\,dv`$ is therefore

```math
A_0^5U_{ij}V_{kl}(l-k)q^{j+l}\frac{q^{i+k-j-l}-1}{j+l-i-k}.
```

The denominator cannot vanish since total degree is five. Sum the twelve pairs of quadratic and cubic monomials (including any zero coefficients) and both tails. Collecting in $`m=(t_1+t_2)/2`$, $`h=(t_2-t_1)/2`$, gives

```math
\mathcal F\simeq\frac{2G\beta\tanh\delta}{15\sqrt6}A_0^5q(1-q)(t_2-t_1)
[(1+10q+q^2)(1-3m^2)-3h^2(1-q)^2].
```

For the two faces, $`t_{1,2}=\chi(y\mp S/2)^2`$, giving $`t_2-t_1=2\chi Sy`$, $`m=\chi(y^2+S^2/4)`$, $`h=\chi Sy`$. Direct substitution yields the stated polynomial of order five in $`y=x+M`$:

```math
g(y)=KSy[1-3\chi^2(y^4+B S^2 y^2+S^4/16)].
```

Differentiate twice to obtain $`-6KS\chi^2y(10y^2+3BS^2)`$. The stationary force is exactly odd about $`x=-M`$ in the full two-identical-face model because $`y\to-y`$ swaps the tags.

Numerical cross-check: with $`x=0.6,S=1,M=0.22`$ and other paper parameters, the full integral and leading formula agree to about 0.1474% at $`A_0=0.25`$, 0.00937% at $`A_0=0.125`$, and 0.000596% at $`A_0=0.0625`$. This verifies the limiting expansion, not its physical calibration. The output uses a 32,000-interval trapezoidal integration with 16 overlap lengths of padding beyond each endpoint.

### Three-reading bound

In the parameter regime with $`KS>0`$, positive first coefficient, and nonzero $`\chi,S`$, write $`g(y)=a y-b y^3-c y^5`$ with positive $`a,b,c`$. Set $`F_+=g(M+x)`$, $`F_0=g(M)`$, $`F_-=g(M-x)`$, $`M>0`$, $`x>0`$ and $`g'(M+x)\ge0`$.

The symmetric second difference of the cubic and quintic terms is

```math
g(M+x)+g(M-x)-2g(M)=-6bMx^2-20cM^3x^2-10cMx^4\le0.
```

It follows that $`F_+-F_-\ge2(F_+-F_0)`$. For the other side, define $`j(t)=g'(M+x-t)`$. Since $`j''(t)=g'''(M+x-t)=-6b-60c(M+x-t)^2\le0`$ and $`j(0)\ge0`$, concavity implies $`j(2t)\le2j(t)-j(0)\le2j(t)`$. Integration over $`0\le t\le x`$, with substitution $`s=2t`$, yields $`F_+-F_-\le4(F_+-F_0)`$.

The offset-independent differential statement is

```math
2(F_+-F_0)\le F_+-F_-\le4(F_+-F_0).
```

With corrected zero and $`F_+>0`$ divide through by it to recover $`4R-3\le R_{\rm rev}\le2R-1`$. A nonconstant drift, changed preparation, insufficient equilibration, or departure from the two-face polynomial invalidates this particular test.

### Fixed energy and retention

If the two cells obey the same linear field-to-charge relation and $`r=|q_2/q_1|`$, fixed $`E_1^2+E_2^2`$ gives normalized difference $`(r^2-1)/(r^2+1)`$. At small tags all higher-order layer corrections vanish and the force is proportional to their difference. At zero bias with common exponential charge decay, each tag scales as $`e^{-2t/\tau_q}`$, so the leading nonzero response linear in the tags has that decay rate. Neither is a general rule for independently moving charge populations, unequal material weights, or no continuing drive.

### Phase reflection

For $`t_1=t_0+a\cos(\omega t+\phi_1)`$ and $`t_2=t_0+a\cos(\omega t+\phi_2)`$, replace $`\omega t`$ by $`-\omega t-(\phi_1+\phi_2)`$. Cosine is even; the tags exchange. The quasistatic force of a matched two-site geometry is antisymmetric under exchange. Integration over a full period with this measure-preserving reflection gives zero. It also gives zero for identical periodic waveforms that are even about a common time origin before the phase shifts, or whenever the cycle's joint tag distribution is invariant under exchange. It is not a finite-rate result or a theorem for every time-asymmetric identical waveform.

For a mathematical counterexample to the latter generalization, use an identical periodic three-level tag waveform in each group, cycling through $`0,1,2`$ with equal durations and a one-third-period shift. The three paired values over a cycle are $`(0,1),(1,2),(2,0)`$. For $`q=1/2`$ in the leading weak-amplitude two-site expression above, divide the force by the common coefficient $`2G\beta\tanh\delta\,A_0^5q(1-q)/(15\sqrt6)`$. The three results are $`11/8,-289/8,53/2`$, respectively. Their sum is $`-33/4`$, not zero; the cycle average is $`-11/4`$ times the same coefficient. This is an idealized quasistatic mathematical example; it can be approximated by a smooth time-asymmetric waveform with transition intervals short relative to the period but long relative to the local relaxation time. No waveform or physical enhancement is asserted for an apparatus. With identical groups and a single common periodic waveform, zero phase and half-period phase still give the quasistatic exchange null by translation symmetry, even if the waveform is not reflection-even.

## 6. Separate illustrative partition derivation

The derivation, exact partition series and higher-order expansion are retained in the [separate mathematical supplement](../supplements/rotor/README.md). This example is not a constitutive assumption of the main PT3.51 model.

## 7. Separate illustrative operator derivation

The operator identities and trace derivation are retained in the [separate mathematical supplement](../supplements/quantum/README.md). The additional assumptions of that example are not part of the effective model.

## 8. Separate near-field comparator

The following is a separate conventional-field discriminator, **not** part of the core derivation. In a passive linear, near-equilibrium two-body channel with one common nonnegative spectral measure $`d\mu`$ for in-plane wave number $`k`$ and angular frequency $`\omega`$, define drag coefficient $`\gamma`$, thermal conductance per area $`\kappa_T`$, and stationary lateral thermal stress coefficient $`a_T`$ by

```math
\gamma=\int k^2 d\mu,\quad \kappa_T=\frac1T\int\omega^2 d\mu,\quad a_T=\frac1T\int k\omega d\mu.
```

These forms apply only if the actual channel has the specified positive measure and matching response definitions. Cauchy–Schwarz gives

```math
T a_T^2\le\gamma\kappa_T,\qquad |p_{\rm lat}|\le|\Delta T|\sqrt{\gamma\kappa_T/T}.
```

Units: $`\gamma`$ N s/m³, $`\kappa_T`$ W/(m² K), $`a_T`$ Pa/K. The two sides of the coefficient inequality have units Pa²/K. The inequality is not a universal bound for active or nonlinear media, arbitrary supported static forces, or heterogeneous measurement conditions. Heat transfer alone measures a sum of fluxes, not signed momentum: at paired $`\pm k`$, $`\Phi_\pm=(q\pm s)/2`$ with $`|s|\le q`$; a heat sum $`q`$ does not fix momentum contrast $`s`$. A direction-selective thermal force can exist in specific nonreciprocal, externally driven geometries [10].

An ideal single-pass, weak-layer comparator makes an additional depth test possible. Suppose four identical thin layers, separated by $`h`$, modulate a common evanescent kernel with attenuation $`e^{-2\kappa_z d}`$. With matched small perturbations A/B of opposite sign, define normalized half-differences N for ABBA versus BAAB and D for ABAB versus BABA. With $`U=e^{-2\kappa_z h}`$, each mode contributes proportional to

```math
N\propto(1-U)(1-U^2),\qquad D\propto(1-U)(1+U^2).
```

The identity $`(1+U^2)N=(1-U^2)D`$ implies the solid broadband gap-shift null

```math
N(d)+N(d+2h)-D(d)+D(d+2h)=0.
```

It holds for common signed spectral weights and unchanged attenuation between gap shifts even when the single-mode ratio cannot be used broadband. The N profiles preserve the first depth moment; D profiles do not. Multiple scattering, different spectra, altered fields, changed layers or conventional depth effects may invalidate or mimic the null. This test alone neither identifies a carrier nor measures force. In a rotationally symmetric planar geometry with only a normal axial bias, a 180° rotation can force the integrated lateral response to zero. These symmetry and capacity controls help distinguish a particular thermal channel from other mechanisms; they do not establish the statistical-force hypothesis.

## 9. Numerical methodology and limitations

The [Python program](../reproduce.py) uses explicit formulas and fixed synthetic inputs, not optimized fits. It truncates spatial integration after sixteen decay lengths, uses composite trapezoidal evaluation of $`-\int p\,dw`$, and separately compares grid sizes, weak-amplitude limits, rate identities, and exact sign/null predictions. In exact arithmetic a retraced profile has zero; floating-point residuals are kept in the output to avoid presenting numerical roundoff as force. The figures regenerate from the CSV tables.

The separate [matrix-based verification](../scripts/verify_model_structure.py) constructs real 3×3 tensors independently of the original implementation, checks the analytic invariant formulas and physical-weight normalization, compares quadrature forms, and evaluates spatial refinement of a fixed continuum weight profile. Run it with Python 3.10+ from the repository root:

    python scripts/verify_model_structure.py

This structural test uses only synthetic inputs and does not modify the original verification results. Agreement demonstrates mathematical equivalence under the postulates only. A physical claim requires the independent measurements specified in the [validation manual](validation.md).
