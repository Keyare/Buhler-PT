# Is the predicted microwave signal visible in space?

[Candidate 1151906](README.md) · [NASA data](firas_monopole_spec_v1.txt) · [Reproduce the fit](firas.py)

**We find no significant excess matching this spectrum.** A fit to 43 COBE/FIRAS channels gives a peak brightness of 4.64 ± 11.13 kJy/sr, or 0.42 standard deviations above zero. This tests one proposed spectrum for one of the eleven candidates. A general abundance in space cannot be inferred from this result.

## Emission model

Use the unperturbed m → b transition from the [candidate calculation](README.md). With two independent radiative channels the ordinary photon fraction and spontaneous rate are

```math
b_{\rm vis}=\frac{\eta^2}{1+\eta^2}=0.04875,\qquad
A_{\rm vis}=b_{\rm vis}\Gamma_m=1.58435\times10^{-8}\ {\rm s}^{-1}.
```

The nominal frequency is 99.228257 GHz. Assuming exponential lifetimes and no additional dephasing, the coherence amplitude decays at half the sum of the state decay rates. The corresponding full width at half maximum is

```math
W=\frac{\Gamma_m+\Gamma_b}{2\pi}=135.805876\ {\rm GHz}.
```

This calls for a broadband test. The width exceeds the nominal frequency, so an isolated narrow-line approximation is unreliable. Use a trial energy profile normalized over positive frequencies. With $`g=W/2`$,

```math
Z=\frac12+\frac1\pi\arctan\frac{\nu_0}{g},\qquad
\phi(\nu)=\frac{g}{\pi Z[(\nu-\nu_0)^2+g^2]},\quad \nu>0.
```

Assume optically thin isotropic spontaneous emission with no appreciable redshift. Let $`N=\langle\int n_m f_{\rm esc}\,dl\rangle`$ be the sky-averaged column of excited particles contributing to the monopole, with a frequency-independent escape fraction. Each decay in this channel contributes energy Δ distributed according to the trial profile. The specific intensity in SI units is

```math
I_\nu=\frac{N A_{\rm vis}\Delta}{4\pi}\phi(\nu).
```

Multiply by $`10^{23}`$ to obtain kJy/sr. For uniform density and full coverage, $`N=n_m f_{\rm esc} L`$. The pressure law in the [transport calculation](README.md) would require $`n_m=2|\Pi|/(V|I|)`$ for a specified nonzero response. Relating it to an astronomical column requires an independent path length, population distribution and visibility.

## Observations and fit

The [NASA LAMBDA release](https://lambda.gsfc.nasa.gov/product/cobe/firas_monopole_get.html) supplies the [monopole table](https://lambda.gsfc.nasa.gov/data/cobe/firas/monopole_spec/firas_monopole_spec_v1.txt). We use columns 1, 3 and 4 for wavenumber, residual and uncertainty. Multiply the wavenumber in inverse centimetres by 100c to obtain hertz. The channels span 68.05–639.46 GHz. The two nearest channels bracket the proposed centre.

| Frequency (GHz) | FIRAS residual ± 1σ (kJy/sr) | Predicted signal per 10²⁰ m⁻² (kJy/sr) |
|---:|---:|---:|
| 95.334 | 15 ± 25 | 4.788 |
| 108.825 | 4 ± 23 | 4.709 |

Following [Fixsen et al. (1996), §3.3, §6.1 and Table 4](https://arxiv.org/pdf/astro-ph/9605054), approximate the covariance by $`C_{ij}=\sigma_i\sigma_j Q_{|i-j|}`$ using channel lag. The [code](firas.py) includes all 43 lag coefficients. With $`B_\nu(T)`$ denoting Planck brightness, the three nuisance spectra fitted alongside the signal are

```math
X=\left(\partial_T B_\nu(2.725\,{\rm K}),\quad
\nu^2 B_\nu(9\,{\rm K}),\quad
\nu^2\partial_T B_\nu(9\,{\rm K})\right).
```

Use the tabulated channel centres. Write $`C=LL^{\mathsf T}`$, and let R project orthogonally away from the columns of $`L^{-1}X`$. For residuals y and signal template t per 10²⁰ m⁻², define $`r=RL^{-1}y`$ and $`p=RL^{-1}t`$. The signed least-squares amplitude and its standard error are

```math
\hat a=\frac{p^{\mathsf T}r}{p^{\mathsf T}p},\qquad
\sigma_a=(p^{\mathsf T}p)^{-1/2},\qquad
N_{95}=10^{20}(\hat a+1.64485\sigma_a)\ {\rm m}^{-2}.
```

The fit gives $`\hat a=0.9653\pm2.3176`$. Adding the signal changes χ² from 49.77 for 40 degrees of freedom to 49.60 for 39. These values use the published rounded table and approximate covariance. The original analysis reports 46 for 40 degrees of freedom. This check omits a full instrumental response and foreground reanalysis.

## Dependence on the assumptions

The table gives one-sided 95% Gaussian upper endpoints from the signed fit. Each variation changes one assumption.

| Emission or foreground model | Excited column endpoint (m⁻²) |
|---|---:|
| Positive-frequency Lorentzian | 4.78 × 10²⁰ |
| Gaussian with the same width | 3.29 × 10²⁰ |
| Damped oscillator | 6.50 × 10²⁰ |
| Lorentzian with a free chemical-potential distortion | 1.85 × 10²¹ |

The large width makes the line shape and visible decay rate especially uncertain. The results apply only to the assumed diffuse, freely radiating component. A local population, a different branching fraction, absorption, a different level structure or a different spectrum would require a separate calculation. There is no detection here of the proposed particle or a source capable of maintaining the excited population.

Run from the repository root with Python 3.9 or later and NumPy. The second command prints the channel comparison as CSV. The program reads the local NASA table, checks its digest and compares two numerical solutions of the fit.

```sh
python -B supplements/stark/firas.py
python -B supplements/stark/firas.py --channels
```
