"""Fit the proposed 1151906 spectrum to the COBE/FIRAS monopole residuals.

Python 3 and NumPy. Use --channels for the baseline comparison in CSV format.
NASA LAMBDA, FIRAS monopole spectrum v1 (trailing whitespace removed)
https://lambda.gsfc.nasa.gov/data/cobe/firas/monopole_spec/firas_monopole_spec_v1.txt
Fixsen et al. (1996), ApJ 473, 576, Table 4, §3.3, Eq. 3 and §6.1
https://arxiv.org/pdf/astro-ph/9605054
"""
import argparse
from hashlib import sha256
from math import erf, pi, sqrt
from pathlib import Path
import sys

import numpy as np

from candidate import model, read_rows

C, H, K = 299792458, 6.62607015e-34, 1.380649e-23
T = 2.725
COLUMN = 1e20  # excited particles per square metre per unit fit amplitude
Z95 = 1.6448536269514722  # one-sided Gaussian endpoint for the signed fit
# Lag in channel indices. The tabulated frequencies have been rounded.
Q = np.array([
    1, .176, -.203, .145, .077, -.005, -.022, .032, .053, .025, -.003,
    .007, .029, .029, .003, -.002, .016, .020, .011, .002, .007, .011,
    .009, .003, -.004, -.001, .003, .003, -.001, -.003, .000, .003,
    .009, .015, .008, .003, -.002, .000, -.006, -.006, .000, .002, .008
])


def observations():
    path = Path(__file__).with_name("firas_monopole_spec_v1.txt")
    digest = sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    if digest != "eb869ff72bbd964b4bdf9b9d2edd3b810ff8790fd80b9c6422070c0f8a44f6a3":
        raise ValueError("Check the FIRAS data file against the cited release.")
    wavenumber, _, residual, error, galaxy = np.loadtxt(path).T
    index = np.arange(len(Q))
    cov = np.outer(error, error) * Q[np.abs(index[:, None] - index)]
    return wavenumber * 100 * C, residual, cov, galaxy


def blackbody(nu, temp):
    """Planck brightness in kJy/sr and its derivative per kelvin."""
    x = H * nu / (K * temp)
    b = 1e23 * 2 * H * nu**3 / C**2 / np.expm1(x)
    return b, b * x / temp / (-np.expm1(-x))


def profiles(nu, center, width):
    """Unit-area energy templates on positive frequencies in Hz."""
    g = width / 2
    norm = .5 + np.arctan(center / g) / pi
    s = width / sqrt(8 * np.log(2))
    area = .5 * (1 + erf(center / (s * sqrt(2))))
    return {
        "Lorentzian": g / (pi * norm * ((nu - center)**2 + g**2)),
        "Gaussian": np.exp(-.5 * ((nu - center) / s)**2) / (s * sqrt(2 * pi) * area),
        "Oscillator": (2 * width / pi) * nu**2 / ((nu**2 - center**2)**2 + (width * nu)**2),
    }


def fit(y, cov, foregrounds, signal):
    """Whiten the data and project out all nuisance spectra before fitting."""
    lower = np.linalg.cholesky(cov)
    design = np.linalg.solve(lower, np.column_stack(foregrounds))
    basis, _ = np.linalg.qr(design / np.linalg.norm(design, axis=0))
    pair = np.linalg.solve(lower, np.column_stack([y, signal]))
    r, p = (pair - basis @ (basis.T @ pair)).T
    best, sigma = (p @ r) / (p @ p), 1 / np.linalg.norm(p)
    residual = r - best * p
    # Cross-check against a simultaneous fit to signal and backgrounds.
    full = np.column_stack([pair[:, 1], design])
    scale = np.linalg.norm(full, axis=0)
    row = np.linalg.pinv(full / scale)[0] / scale[0]
    np.testing.assert_allclose([best, sigma], [row @ pair[:, 0], np.linalg.norm(row)],
                               rtol=1e-8, atol=1e-9)
    return best, sigma, best + Z95 * sigma, r @ r, residual @ residual


def main(channels):
    m = model(read_rows()[0])
    center = m["nu"]
    width = (m["gm"] + m["gb"]) / (2 * pi)
    np.testing.assert_allclose(center / 1e9, 99.228257, rtol=1e-6)
    # Uniform, optically thin spontaneous emission. Convert SI to kJy/sr.
    factor = COLUMN * m["avis"] * m["delta"] * 1e23 / (4 * pi)
    nu, y, cov, galaxy = observations()
    _, dt = blackbody(nu, T)
    dust, ddust = blackbody(nu, 9.)
    foregrounds = [dt, (nu / 1e11)**2 * dust, (nu / 1e11)**2 * ddust]
    x = H * nu / (K * T)
    shapes = profiles(nu, center, width)
    signal = factor * shapes["Lorentzian"]
    best, sigma, limit, null, fitted = fit(y, cov, foregrounds, signal)
    if channels:
        data = np.column_stack([nu / 1e9, y, np.sqrt(np.diag(cov)), signal,
                                signal * best, signal * limit])
        np.savetxt(sys.stdout, data, fmt="%.10g", delimiter=",", comments="",
                   header="GHz,residual_kJy_sr,sigma_kJy_sr,model_per_1e20_m2_kJy_sr,"
                          "signal_best_kJy_sr,signal_upper95_kJy_sr")
        return
    peak = factor * profiles(center, center, width)["Lorentzian"]
    print(f"1151906   center {center/1e9:.6f} GHz   FWHM {width/1e9:.6f} GHz")
    print(f"Peak {peak*best:.3f} +/- {peak*sigma:.3f} kJy/sr   z = {best/sigma:.4f}")
    print(f"Chi-squared (dof)   without signal {null:.3f} (40)   with signal {fitted:.3f} (39)")
    print("Excited column in m^-2        signed fit       1 sigma     upper 95%")
    tests = [(key, foregrounds, factor * shape) for key, shape in shapes.items()]
    # Only one change per row, starting with the Lorentzian model.
    tests += [
        ("Tabulated Galaxy", [dt, galaxy], signal),
        ("Free mu distortion", [*foregrounds, dt / x], signal),
        ("Free y distortion", [*foregrounds, dt * (x / np.tanh(x / 2) - 4)], signal),
        ("Empty lower level + CMB", foregrounds, signal / (-np.expm1(-x))),
    ]
    for label, terms, template in tests:
        b, e, u, _, _ = fit(y, cov, terms, template)
        print(f"{label:25} {COLUMN*b:14.6e} {COLUMN*e:13.6e} {COLUMN*u:13.6e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--channels", action="store_true", help="print the 43 channels as CSV")
    main(parser.parse_args().channels)
