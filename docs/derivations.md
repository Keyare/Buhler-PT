# Mathematical derivations and verification notes

This appendix uses the sign and unit conventions in [the theory paper](theory.md). Its proofs are conditional on the explicitly stated models. They do not prove that the interaction exists in nature.

## 1. Planar electrostatics and the matched-profile construction

1. In a planar, uniform linear dielectric with explicit trapped charge, $dE/dz=\rho_t/\epsilon$. Integration gives $E(z)=E_L+\epsilon^{-1}\int_0^z\rho_t(s)ds$.
2. Average over the thickness using the imposed voltage $V$. Exchanging order of integration gives

$$V=dE_L+\frac1\epsilon\int_0^d(d-s)\rho_t(s)ds.$$

3. Divide by $dE_*$ and write the two moments $S,M$ as in the paper. Since $(1-s/d)=1/2-(s/d-1/2)$, $E_L/E_*=x+M-S/2$. Add the integrated field jump $S$ to obtain $E_R/E_*=x+M+S/2$.
4. For equal intervals a field jump equals integrated sheet charge divided by $\epsilon$; subtracting the mean field sets the zero-voltage condition. Given sheet jumps $(2,0,3,1)$ we start from $(0,2,2,5,6)$ and subtract mean 3 to obtain $(-3,-1,-1,2,3)$. Apply the same calculation to the complementary jumps $(1,3,0,2)$ and the symmetric construction $(3-\sqrt3,\sqrt3,\sqrt3,3-\sqrt3)$.
5. Direct multiplication yields equal squared field sums of 24. For equal interval thickness $\Delta z$, stored field energy per area is $\epsilon\Delta z\sum_i E_i^2/2$. Boundary fields and outer boundary conditions agree exactly. The fields of B satisfy $E_B(z)=-E_A(d-z)$ at zero bias, so the **squared** local fields are spatial mirrors. The squared field of C is symmetric at zero bias.

In the ideal capacitor alone, summing all internal material and electrode forces or integrating Maxwell stress on a closed exterior surface yields no static self-force without a difference in exterior stress. This is an independent conventional constraint, not part of the hypothetical external force term.

## 2. Tensor invariants

Write $a_i=A_0e^{-|z-z_i|/\ell}$ and let $R e^{2i\bar\psi}=\sum_i a_ie^{2i\psi_i}$. In a rotated transverse basis with axes $\bar\psi$, the sum of the $D_i$ terms is diagonal with entries $(R/\sqrt2,-R/\sqrt2,0)$. Adding the $P$ term gives eigenvalues

$$h_1=R/\sqrt2-Y/\sqrt6,\quad h_2=-R/\sqrt2-Y/\sqrt6,\quad h_3=2Y/\sqrt6.$$

Their sum is zero. Squaring and summing gives $u=(R^2+Y^2)/2$. Their product equals the cubic trace divided by three and gives $v=Y(Y^2-3R^2)/(3\sqrt6)$. The characteristic polynomial is $h^3-uh-v$. Its discriminant is $4u^3-27v^2\ge0$ because all eigenvalues are real. This fixes the allowed invariant region.

This derivation shows why a common transverse rotation leaves both invariants fixed and why only doubled relative axis angles appear. The material ansatz itself remains a postulate.

## 3. Stationary probability and thermodynamic drive

Set $A_+=k_+^++k_-^+$ and $A_-=k_+^-+k_-^-$. The linear master equation is $\dot p=A_+-(A_++A_-)p$. At fixed $H$ it has a single stationary value $p_*=A_+/(A_++A_-)$ and

$$p(t)=p_*+[p(0)-p_*]e^{-t(A_++A_-)}.$$

Substituting the assumed rates,

$$\frac{p_*}{1-p_*}=e^w\frac{\cosh(\beta u+\delta)}{\cosh(\beta u-\delta)}.$$

Use $\cosh(x\pm y)=\cosh x\cosh y(1\pm\tanh x\tanh y)$ to obtain $b(u)=2\operatorname{atanh}[\tanh(\beta u)\tanh\delta]$; hence $p_*=\operatorname{logistic}(w+b)$.

The product of forward rates around the + forward / − backward cycle divided by the reverse product is $\exp(4\delta)$; its dimensionless affinity is $4\delta$. Conservation of population gives $J_+=-J_-$. Direct substitution gives $J_+=(k_+^+ k_-^- - k_+^- k_-^+)/(A_++A_-)=2k_0^2\sinh(2\delta)/(A_++A_-)$. With local detailed balance, entropy production in units of $k_B$ per center per second is $4\delta J_+\ge0$. At a canonical common thermal temperature the corresponding dissipation is $\Theta 4\delta J_+$. Other reservoirs or temperatures need an explicit thermodynamic interpretation rather than this single-temperature expression.

The form is a concrete two-channel realization, informed by independent work on nonequilibrium statistical forces and stochastic thermodynamics [1–3]. The existence of these rate channels for a particular material or carrier is not derived.

## 4. Statistical-force sign, exact nulls, and bounds

For a slowly translated source at coordinate $X$ and a bath coordinate $x$, $z=x-X$ and $\partial_X=-\partial_z$. The generalized force on the source from one center in sector $s$ is $-\partial_X U_s=-\Theta\partial_z\ln Z_s$. Weight this by the stationary populations $p$ and $1-p$. Under uniform density and equal exterior endpoints:

$$F=-\rho_{\rm ext}\Theta A\int \partial_z\ln Z_-\,dz
-\rho_{\rm ext}\Theta A\int p\,dw,$$

where the first term vanishes. For a finite source the profile starts and ends at $H=0$, so the second integral is a closed spatial path. There is no assumption that the source has traversed a mechanical cycle.

The exact gradient identities are

$$dp=p(1-p)(dw+b'(u)du),$$

$$d(p\,dw)=p(1-p)b'(u)du\wedge dw,$$

$$d\ln(1+e^{w+b})=p(dw+db).$$

Thus $\oint p\,dw=-\oint p\,db$. If the drive or activity gate vanishes, $b$ is constant and both integrals vanish. If $w=w(u)$ only, $p$ also depends only on $u$ and the path integral of a single-valued function vanishes. A path followed and then retraced always has zero integral regardless of the gate.

Since $0\le p\le1$ and $\oint db=0$, subtract 1/2 from $p$ to establish the general dimensionless bound $|\mathcal F|\le\frac12\operatorname{TV}(b)$, where TV is total variation along the path. For a simple once-traversed loop in $(b,w)$, apply Stokes and integrate $p(1-p)$ over $w$, which integrates to at most 1 at fixed $b$. Then $|\mathcal F|\le\max b-\min b\le2|\delta|$ for $u\ge0$ and fixed $\beta,\delta$. This simple-loop bound is not a general multiple-winding bound.

Under a complete mirror $H(z)\mapsto H(-z)$, the oriented path reverses, yielding $\mathcal F_{\rm mirror}=-\mathcal F$. For common rotations $H\mapsto RHR^\mathsf T$, the invariants are identical. Voltage reversal alone need not be a mirror. These statements assume the bath, density, supports, and gate transform as specified.

## 5. Weak-amplitude two-site expression

Take equal transverse axes, $a=A_0e^{-|z-z_1|/\ell}$, $c=A_0e^{-|z-z_2|/\ell}$, $R=a+c$, $Y=t_1a+t_2c$. Then $u=(R^2+Y^2)/2$ is homogeneous of degree 2 in $(a,c)$ and $v=Y(Y^2-3R^2)/(3\sqrt6)$ is of degree 3. The leading $w=Gv$ model has

$$b=2\beta u\tanh\delta+O(u^3),\qquad p=1/2+(Gv+b)/4+O((Gv+b)^3).$$

The constant term and the term proportional to $v$ are exact differentials around the loop. Consequently

$$\mathcal F=-\frac{G\beta\tanh\delta}{2}\oint u\,dv+O(A_0^9)$$

for fixed finite tags and fixed gate parameters as $A_0\to0$. For the microscopic fifth-order corrected $w$, a new term can enter at $A_0^7$; do not claim the same truncation error for that realization.

To evaluate $\oint u\,dv$ without numerical quadrature, translate positions to $z_1=0,z_2=s$ and set $q=e^{-s/\ell}$. Expand $u=\sum_{i+j=2}U_{ij}a^ic^j$ and $v=\sum_{k+l=3}V_{kl}a^kc^l$ from the polynomials above.

* On the left tail $c=qa$, $u\propto a^2$, $v\propto a^3$; the contribution is $3u(0)v(0)/5$.
* On the right tail $a=qc$, the contribution is $-3u(s)v(s)/5$.
* On the interval between sites, $a=A_0e^{-z/\ell}$, $c=A_0qe^{z/\ell}$, and $dv/dz=\sum(l-k)V_{kl}a^kc^l/\ell$.
* Each middle term in $\int u\,dv$ is therefore

$$A_0^5U_{ij}V_{kl}(l-k)q^{j+l}\frac{q^{i+k-j-l}-1}{j+l-i-k}.$$

The denominator cannot vanish since total degree is five. Sum the twelve pairs of quadratic and cubic monomials (including any zero coefficients) and both tails. Collecting in $m=(t_1+t_2)/2$, $h=(t_2-t_1)/2$, gives

$$
\mathcal F\simeq\frac{2G\beta\tanh\delta}{15\sqrt6}A_0^5q(1-q)(t_2-t_1)
[(1+10q+q^2)(1-3m^2)-3h^2(1-q)^2].
$$

For the two faces, $t_{1,2}=\chi(y\mp S/2)^2$, giving $t_2-t_1=2\chi Sy$, $m=\chi(y^2+S^2/4)$, $h=\chi Sy$. Direct substitution yields the stated polynomial of order five in $y=x+M$:

$$g(y)=KSy[1-3\chi^2(y^4+B S^2 y^2+S^4/16)].$$

Differentiate twice to obtain $-6KS\chi^2y(10y^2+3BS^2)$. The stationary force is exactly odd about $x=-M$ in the full two-identical-face model because $y\to-y$ swaps the tags.

Numerical cross-check: with $x=0.6,S=1,M=0.22$ and other paper parameters, the full integral and leading formula agree to about 0.1474% at $A_0=0.25$, 0.00937% at $A_0=0.125$, and 0.000596% at $A_0=0.0625$. This verifies the limiting expansion, not its physical calibration. The output uses a 32,000-interval trapezoidal integration with 16 overlap lengths of padding beyond each endpoint.

### Three-reading bound

In the parameter regime with $KS>0$, positive first coefficient, and nonzero $\chi,S$, write $g(y)=a y-b y^3-c y^5$ with positive $a,b,c$. Set $F_+=g(M+x)$, $F_0=g(M)$, $F_-=g(M-x)$, $M>0$, $x>0$ and $g'(M+x)\ge0$.

The symmetric second difference of the cubic and quintic terms is

$$g(M+x)+g(M-x)-2g(M)=-6bMx^2-20cM^3x^2-10cMx^4\le0.$$

It follows that $F_+-F_-\ge2(F_+-F_0)$. For the other side, define $j(t)=g'(M+x-t)$. Since $j''(t)=g'''(M+x-t)=-6b-60c(M+x-t)^2\le0$ and $j(0)\ge0$, concavity implies $j(2t)\le2j(t)-j(0)\le2j(t)$. Integration over $0\le t\le x$, with substitution $s=2t$, yields $F_+-F_-\le4(F_+-F_0)$.

The offset-independent differential statement is

$$2(F_+-F_0)\le F_+-F_-\le4(F_+-F_0).$$

With corrected zero and $F_+>0$ divide through by it to recover $4R-3\le R_{\rm rev}\le2R-1$. A nonconstant drift, changed preparation, insufficient equilibration, or departure from the two-face polynomial invalidates this particular test.

### Fixed energy and retention

If the two cells obey the same linear field-to-charge relation and $r=|q_2/q_1|$, fixed $E_1^2+E_2^2$ gives normalized difference $(r^2-1)/(r^2+1)$. At small tags all higher-order layer corrections vanish and the force is proportional to their difference. At zero bias with common exponential charge decay, each tag scales as $e^{-2t/\tau_q}$, so the leading nonzero response linear in the tags has that decay rate. Neither is a general rule for independently moving charge populations, unequal material weights, or no continuing drive.

### Phase reflection

For $t_1=t_0+a\cos(\omega t+\phi_1)$ and $t_2=t_0+a\cos(\omega t+\phi_2)$, replace $\omega t$ by $-\omega t-(\phi_1+\phi_2)$. Cosine is even; the tags exchange. The quasistatic force of a matched two-site geometry is antisymmetric under exchange. Integration over a full period with this measure-preserving reflection gives zero. This is not a finite-rate result.

## 6. Classical orientational partition: cubic and fifth-order coefficients

For uniformly distributed unit vector $n$ in three dimensions, its squared components have the Dirichlet distribution with three parameters $1/2$. This follows, for example, from normalizing three independent zero-mean equal-variance Gaussian components. Diagonalize $H$ with eigenvalues $h_i$ and use the multinomial expansion of $q=n^\mathsf THn=\sum_i h_i n_i^2$. The exact normalized moments obey

$$\sum_{k\ge0}\frac{(3/2)_k}{k!}\langle q^k\rangle t^k=\prod_i(1-h_it)^{-1/2}=(1-ut^2-vt^3)^{-1/2}.$$

Here $(a)_k$ is the rising factorial; this generating series is valid in a neighborhood of zero. Expanding or differentiating the right side gives

$$\langle q\rangle=0,\quad \mu_2=4u/15,\quad \mu_3=8v/35,\quad \mu_5=64uv/231.$$

The canonical partition functions are $Z_\pm=\langle e^{\pm\lambda q}\rangle$. If $\kappa_k$ are the cumulants of $q$, then $\ln Z_\pm=\sum_k(\pm\lambda)^k\kappa_k/k!$. Only odd terms survive their difference. Since $\kappa_3=\mu_3$ and $\kappa_5=\mu_5-10\mu_3\mu_2$,

$$w=\lambda^3\mu_3/3+\lambda^5(\mu_5-10\mu_3\mu_2)/60+O(\lambda^7).$$

Substitution gives $w=(8\lambda^3/105)v[1-(4/55)\lambda^2u+\cdots]$. The leading coefficient and the next term are linked. The exact partition ratio is computed in code without relying on this truncated expansion: if $c_n$ is the coefficient of $t^n$ on the generating-function right side, then

$$c_0=1,\ c_1=0,\quad nc_n=u(n-1)c_{n-2}+v(n-3/2)c_{n-3},$$

with absent negative-index terms zero. Compute $Z_\pm=\sum_n c_n(\pm\lambda)^n/(3/2)_n$ and compare series orders. The full partition functions can alternatively be checked with independent angular quadrature.

For a planar spectrum $(-h,0,h)$ a rotation exchanging opposite eigendirections sends $q\to-q$, preserving the measure; $Z_+=Z_-$ exactly. For weak alignment,

$$\langle n_in_j-\delta_{ij}/3\rangle_s=s\lambda\langle n_in_j n_kn_l\rangle_0 H_{kl}+O(\lambda^2\|H\|^2)=s(2\lambda/15)H_{ij}+\cdots.$$

The isotropic fourth moment is $(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/15$. Thus $C=2\lambda/15$ gives $G_0=225C^3/7$. Taking the weak-field log derivative of $|w/v|$ at fixed small nonzero $v$ gives the independently constrained slope in the paper. At a given nonzero $v$, one must choose real spectra inside $27v^2\le4u^3$; a joint weak-limit extrapolation is necessary.

## 7. Quantum counterpart and testable selection rules

In a pure spin-$j$ representation set $Q=j(j+1)$ and $K=\sum H_{kl}\{J_k,J_l\}/2$. For diagonal traceless $H$, scalar traces of $K^2,K^3$ are rotationally invariant homogeneous polynomials of degree two and three, respectively. Those degrees admit only $u$ and $v$, so evaluate on $H=\operatorname{diag}(-a,-a,2a)$. Then $K=a(3J_z^2-Q)$, $u=3a^2$, $v=2a^3$. For $m=-j,\dots,j$,

$$\langle m^2\rangle=Q/3,\quad\langle m^4\rangle=Q(3Q-1)/15,\quad
\langle m^6\rangle=Q(3Q^2-3Q+1)/21.$$

Expanding $K^2$ and $K^3$ using these exact sums yields the trace moments in the theory. The first moment vanishes. Expansion of $\ln Z_+-\ln Z_-$ for equal opposite couplings gives the coefficient $G_j=\lambda^3Q(4Q-3)(4Q-15)/210$. At spin 1, the vector representation gives $K=-H$ up to basis transformation, so $G_1=-\lambda^3/3$. At 0 or 1/2 the rank-two operator is zero.

At spin 3/2, time reversal commutes with the even-spin tensor and implies twofold Kramers degeneracy. A traceless four-dimensional $K$ then has spectrum $\{a_*,a_*,-a_*,-a_*\}$; from $\langle K^2\rangle=3u$ we obtain $a_*=\sqrt{3u}$. Hence $K^2=3uI$ and $Z_+=Z_-=\cosh(\lambda\sqrt{3u})$ for matched signs. For unequal strengths, $w=\ln\cosh(\lambda_+\sqrt{3u})-\ln\cosh(\lambda_-\sqrt{3u})$ is still a function of $u$ alone. For the specified $u$ gate its closed integral is zero even though the populations are not generally equal.

For unequal strengths in general, use the even second and odd third cumulant in each log partition, obtaining

$$w=\tfrac12(\lambda_+^2-\lambda_-^2)\langle K^2\rangle+\tfrac16(\lambda_+^3+\lambda_-^3)\langle K^3\rangle+O(\|H\|^4).$$

Reversing an independently measured tensor $H\to-H$ and subtracting log odds removes all even components. DC voltage reversal need not accomplish that tensor reversal. For spin $j\ge2$ and matched $\lambda>0$ the coefficient is positive; selection rules are scoped to the pure rank-two interaction with no additional fields or splittings.

The program constructs $J_+$ and $J_-$ explicitly, then $J_x,J_y$ and $J_z$, and multiplies their matrices to check the trace formulas for $j=0,1/2,1,3/2,2,5/2,3$. It also checks $K^2=3uI$ for spin 3/2. These are direct matrix checks, not a physical spin identification.

## 8. Separate near-field comparator

The following is a separate conventional-field discriminator, **not** part of the core derivation. In a passive linear, near-equilibrium two-body channel with one common nonnegative spectral measure $d\mu$ for in-plane wave number $k$ and angular frequency $\omega$, define drag coefficient $\gamma$, thermal conductance per area $\kappa_T$, and stationary lateral thermal stress coefficient $a_T$ by

$$\gamma=\int k^2 d\mu,\quad \kappa_T=\frac1T\int\omega^2 d\mu,\quad a_T=\frac1T\int k\omega d\mu.$$

These forms apply only if the actual channel has the specified positive measure and matching response definitions. Cauchy–Schwarz gives

$$T a_T^2\le\gamma\kappa_T,\qquad |p_{\rm lat}|\le|\Delta T|\sqrt{\gamma\kappa_T/T}.$$

Units: $\gamma$ N s/m³, $\kappa_T$ W/(m² K), $a_T$ Pa/K. The two sides of the coefficient inequality have units Pa²/K. The inequality is not a universal bound for active or nonlinear media, arbitrary supported static forces, or heterogeneous measurement conditions. Heat transfer alone measures a sum of fluxes, not signed momentum: at paired $\pm k$, $\Phi_\pm=(q\pm s)/2$ with $|s|\le q$; a heat sum $q$ does not fix momentum contrast $s$. A direction-selective thermal force can exist in specific nonreciprocal, externally driven geometries [10].

An ideal single-pass, weak-layer comparator makes an additional depth test possible. Suppose four identical thin layers, separated by $h$, modulate a common evanescent kernel with attenuation $e^{-2\kappa_z d}$. With matched small perturbations A/B of opposite sign, define normalized half-differences N for ABBA versus BAAB and D for ABAB versus BABA. With $U=e^{-2\kappa_z h}$, each mode contributes proportional to

$$N\propto(1-U)(1-U^2),\qquad D\propto(1-U)(1+U^2).$$

The identity $(1+U^2)N=(1-U^2)D$ implies the solid broadband gap-shift null

$$N(d)+N(d+2h)-D(d)+D(d+2h)=0.$$

It holds for common signed spectral weights and unchanged attenuation between gap shifts even when the single-mode ratio cannot be used broadband. The N profiles preserve the first depth moment; D profiles do not. Multiple scattering, different spectra, altered fields, changed layers or conventional depth effects may invalidate or mimic the null. This test alone neither identifies a carrier nor measures force. In a rotationally symmetric planar geometry with only a normal axial bias, a 180° rotation can force the integrated lateral response to zero. These symmetry and capacity controls help distinguish a particular thermal channel from other mechanisms; they do not establish the statistical-force hypothesis.

## 9. Numerical methodology and limitations

The [Python program](../reproduce.py) uses explicit formulas and fixed synthetic inputs, not optimized fits. It truncates spatial integration after sixteen decay lengths, uses composite trapezoidal evaluation of $-\int p\,dw$, and separately compares grid sizes, partition series orders, weak-amplitude limits, rate identities, and exact sign/null predictions. In exact arithmetic a retraced profile has zero; floating-point residuals are kept in the output to avoid presenting numerical roundoff as force. The figures regenerate from the CSV tables.

For an independent audit, use quadrature on the actual 3×3 tensor eigenvalues or direct sphere integration rather than the invariant shortcut, increase interval count and exterior margin, and compare with an alternative implementation of $\oint w\,dp$. Any agreement demonstrates mathematical equivalence under the postulates only. A physical claim requires the independent measurements specified in the [validation manual](validation.md).
