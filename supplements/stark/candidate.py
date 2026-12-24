"""PT3.51 candidate calculation in SI units. Run with Python 3.9+."""
import cmath
import csv
from math import exp, expm1, fsum, hypot, isclose, pi, sqrt
from pathlib import Path

# Fixed numerical conventions of the exploratory screen.
ME, E, C = 9.1093837139e-31, 1.602176634e-19, 299792458.
HBAR, H, EPS = 1.054571817e-34, 6.62607015e-34, 8.8541878128e-12
PROFILES = ((-3, -1, -1, 2, 3), (-3, -2, 1, 1, 3),
            (-3, -sqrt(3), 0, sqrt(3), 3))


def read_rows():
    with Path(__file__).with_name("candidates.csv").open(newline="") as src:
        rows = list(csv.DictReader(src))
    assert len(rows) == len({r["id"] for r in rows}) == 11
    assert rows[0]["id"] == "1151906"
    return rows


def model(row):
    mu = float(row["mu_me"]) * ME
    r, eta, fraction = (float(row[j]) for j in ("r_m", "eta", "splitting_fraction"))
    assert min(mu, r, eta, fraction) > 0
    B = HBAR**2 / (2 * mu * r**2)
    delta = fraction * B
    d = E * r / sqrt(3)
    d2 = (1 + eta**2) * d**2

    def rate(energy):
        return d2 * (energy / HBAR)**3 / (3 * pi * EPS * HBAR * C**3)

    gm, gb = rate(delta), rate(2 * B)
    assert gb > gm
    return dict(mass=4*mu, B=B, delta=delta, nu=delta/H, dv=eta*d,
                gm=gm, gb=gb, avis=gm*eta**2/(1 + eta**2))


def stark(m, field):
    """Second-order dispersive shift and induced rate, with exact pole check."""
    x = m["dv"] * field
    z = complex(m["delta"], HBAR * (m["gb"] - m["gm"]) / 2)
    shift = x**2 / z
    exact = 2 * x**2 / (z + cmath.sqrt(z*z + 4*x*x))
    mixing = abs(x / z)
    assert mixing < 0.01
    assert abs(shift - exact) <= 1.01 * abs(shift) * mixing**2
    return shift.real, -2 * shift.imag / HBAR, mixing


def pair(alpha, impulses):
    """First-loss rule for each of two opposite incident directions."""
    assert len(alpha) == len(impulses)
    return fsum(q * (-expm1(-a)) *
                (exp(-fsum(alpha[:i])) - exp(-fsum(alpha[i+1:])))
                for i, (a, q) in enumerate(zip(alpha, impulses)))


def example(m):
    field, speed, time = 1e6, 2.2e5, 1e-9
    u, rate, mix = stark(m, field)
    k, q = rate*time, u/speed
    D = hypot(m["delta"], HBAR * (m["gb"]-m["gm"]) / 2)
    assert time * D / HBAR > 10 and m["gm"] * 5*time < 1e-10
    assert 9*u / (m["mass"] * speed**2 / 2) < 1e-6
    stark(m, 3*field)
    print(f"U (J) = {u:.9g}, induced rate (/s) = {rate:.9g}, mixing = {mix:.9g}")
    print(f"q (kg m/s) = {q:.9g}, k = {k:.9g}, width/gap = {HBAR*(m['gb']-m['gm'])/(2*m['delta']):.8g}")
    expected = -3*q*exp(-9*k)*expm1(-2*k)*expm1(-4*k)
    for name, profile, prediction in zip("ABC", PROFILES, (expected, -expected, 0)):
        assert isclose(fsum(x*x for x in profile), 24) and fsum(profile) == 0
        impulse = pair([k*x*x for x in profile], [q*x*x for x in profile])
        assert isclose(impulse, prediction, rel_tol=1e-10, abs_tol=1e-15*q)
        print(f"{name}  impulse (kg m/s) = {impulse:.9g}, pressure/n (J) = {speed*impulse/2:.9g}")
    lost = -expm1(-24*k)
    print(f"loss fraction = {lost:.9g}, energy per loss (eV) = {(2*m['B']+m['delta'])/E:.9g}")
    print(f"replacement power per area per n (W m) = {speed*lost*(2*m['B']+m['delta']):.9g}")


if __name__ == "__main__":
    rows = read_rows()
    print("ID         Mc^2/MeV   gap/h/GHz    1/Gm (d)  1/Gb (ps)    A_vis (/s)"
          "  | Parity doublet | Stark quenching | Approximate mass analog")
    for row in rows:
        m = model(row)
        print(f"{row['id']} {m['mass']*C**2/E/1e6:11.6g} {m['nu']/1e9:11.6g} "
              f"{1/m['gm']/86400:11.6g} {1/m['gb']*1e12:10.6g} {m['avis']:13.6g}"
              f"  | {row['parity_doublet_analogue']} | {row['stark_quenching_analogue']}"
              f" | {row['approximate_mass_analogue'] or '-'}")
    m = model(rows[0])
    assert isclose(m["nu"], 99.228257e9, rel_tol=1e-8)
    assert isclose(m["gb"], 8.532934836e11, rel_tol=1e-8)
    print(f"1151906  mass (kg) = {m['mass']:.9g}, gap (J) = {m['delta']:.9g}, dipole (C m) = {m['dv']:.9g}")
    example(m)
