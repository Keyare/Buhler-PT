"""Independent structural checks for PT3.51 (Python 3.10+; standard library).

No import of reproduce.py and no experimental input. Original reference files
are read but never overwritten. Print a JSON report and PASS only on success.
The model assumptions are not an established physical interaction.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SQ2 = math.sqrt(2.)
SQ6 = math.sqrt(6.)
D = [[1/SQ2, 0., 0.], [0., -1/SQ2, 0.], [0., 0., 0.]]
P = [[-1/SQ6, 0., 0.], [0., -1/SQ6, 0.], [0., 0., 2/SQ6]]


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def zero():
    return [[0. for _ in range(3)] for _ in range(3)]


def product(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(3))
             for j in range(3)] for i in range(3)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def trace(a):
    return sum(a[i][i] for i in range(3))


def det(a):
    x, y, z = a
    return (x[0]*(y[1]*z[2]-y[2]*z[1])
            - x[1]*(y[0]*z[2]-y[2]*z[0])
            + x[2]*(y[0]*z[1]-y[1]*z[0]))


def norm(a):
    return math.sqrt(sum(a[i][j]**2 for i in range(3) for j in range(3)))


def delta_matrix(a, b):
    return norm([[a[i][j]-b[i][j] for j in range(3)] for i in range(3)])


def matrix(tag, psi):
    c, s = math.cos(psi), math.sin(psi)
    r = [[c, -s, 0.], [s, c, 0.], [0., 0., 1.]]
    rotated = product(product(r, D), transpose(r))
    return [[rotated[i][j]+tag*P[i][j] for j in range(3)] for i in range(3)]


def add_scaled(a, b, coefficient):
    for i in range(3):
        for j in range(3):
            a[i][j] += coefficient*b[i][j]


def discrete(sites, amplitude=.25, ell=1.):
    """Site tuple = (z, tag, angle in radians, physical weight)."""
    elements = [(z, weight, matrix(tag, psi)) for z, tag, psi, weight in sites]

    def evaluate(z):
        h, dh = zero(), zero()
        for loc, weight, mat in elements:
            a = amplitude*weight*math.exp(-abs(z-loc)/ell)
            da = 0. if z == loc else -math.copysign(a/ell, z-loc)
            add_scaled(h, mat, a)
            add_scaled(dh, mat, da)
        return h, dh
    return evaluate


def integral_kernel(z, left, right, ell):
    """Exact convolution and derivative on a constant-density interval."""
    if z <= left:
        value = ell*(math.exp(-(left-z)/ell)-math.exp(-(right-z)/ell))
        return value, value/ell
    if z >= right:
        value = ell*(math.exp(-(z-right)/ell)-math.exp(-(z-left)/ell))
        return value, -value/ell
    a, b = math.exp(-(z-left)/ell), math.exp(-(right-z)/ell)
    return ell*(2-a-b), a-b


def continuum(regions, amplitude=.25, ell=1.):
    """Region = (left, right, density of weight, tag, angle); exact integral."""
    elems = [(lo, hi, density, matrix(tag, psi))
             for lo, hi, density, tag, psi in regions]

    def evaluate(z):
        h, dh = zero(), zero()
        for lo, hi, density, mat in elems:
            value, derivative = integral_kernel(z, lo, hi, ell)
            add_scaled(h, mat, amplitude*density*value)
            add_scaled(dh, mat, amplitude*density*derivative)
        return h, dh
    return evaluate


def quadrature_sites(regions, n):
    sites = []
    for lo, hi, density, tag, psi in regions:
        dz = (hi-lo)/n
        for i in range(n):
            sites.append((lo+(i+.5)*dz, tag, psi, density*dz))
    return sites


def invariants(h):
    h2 = product(h, h)
    return trace(h2)/2, det(h), h2


def direct_rates(u, w, beta=1., delta=1., k0=1.):
    # Evaluate the four elementary rates, not the shortcut gate formula.
    ap = k0*math.exp(beta*u+w/2+delta)
    am = k0*math.exp(beta*u-w/2-delta)
    bp = k0*math.exp(-beta*u+w/2-delta)
    bm = k0*math.exp(-beta*u-w/2+delta)
    total = ap+am+bp+bm
    p = (ap+bp)/total
    return p, total, ap*(1-p)-am*p


def shortcut(z, sites, amplitude=.25, ell=1.):
    # The independently published closed-form invariant identity.
    a = [amplitude*weight*math.exp(-abs(z-loc)/ell)
         for loc, tag, psi, weight in sites]
    y = sum(c*site[1] for c, site in zip(a, sites))
    xr = sum(c*math.cos(2*site[2]) for c, site in zip(a, sites))
    xi = sum(c*math.sin(2*site[2]) for c, site in zip(a, sites))
    r2 = xr*xr+xi*xi
    return (r2+y*y)/2, y*(y*y-3*r2)/(3*SQ6)


def force_midpoint(evaluate, breaks, dx=.015, G=1., beta=1., delta=1.):
    """Independent derivative integral at midpoints, split at all cusps."""
    f = 0.
    for lo, hi in zip(breaks, breaks[1:]):
        n = max(1, math.ceil((hi-lo)/dx))
        step = (hi-lo)/n
        for i in range(n):
            h, dh = evaluate(lo+(i+.5)*step)
            u, v, h2 = invariants(h)
            p, _, _ = direct_rates(u, G*v, beta, delta)
            # d(tr(H^3)/3)/dz = tr(H^2 dH/dz)
            grad_w = G*trace(product(h2, dh))
            f -= (p-.5)*grad_w*step
    return f


def force_loop(evaluate, left, right, n=16000, G=1., beta=1., delta=1.):
    """Trapezoidal p dw and integration-by-parts form, with endpoint term."""
    sums = [0., 0.]
    initial = previous = None
    for i in range(n+1):
        h, _ = evaluate(left+(right-left)*i/n)
        u, v, _ = invariants(h)
        w = G*v
        p, _, _ = direct_rates(u, w, beta, delta)
        if i:
            op, ow = previous
            sums[0] -= .5*(p+op)*(w-ow)
            sums[1] += .5*(w+ow)*(p-op)
        else:
            initial = (p, w)
        previous = (p, w)
    sums[1] -= p*w-initial[0]*initial[1]
    return sums


def breaks_for(sites, margin=16.):
    x = sorted(set(s[0] for s in sites))
    return [x[0]-margin, *x, x[-1]+margin]


def main():
    report = {"scope": "Independent numerical tests of model identities only"}
    sites = [(-1., .21, .3, .7), (-.2, .61, -.18, 1.2), (.8, .15, .7, .9)]
    z_values = [-3+i*.04 for i in range(151)]
    evaluator = discrete(sites)
    errors = []
    for z in z_values:
        h, _ = evaluator(z)
        u, v, h2 = invariants(h)
        u2, v2 = shortcut(z, sites)
        errors.append(max(abs(trace(h)), abs(u-u2), abs(v-v2),
                          abs(v-trace(product(h2, h))/3)))
        require(27*v*v <= 4*u**3+1e-14, "real traceless invariant domain")
    report["max_matrix_invariant_error"] = max(errors)
    require(max(errors)<1e-13, "full matrix/shortcut agreement")
    # In-place refinement: replace a weight by subweights at the same location.
    split = [(z,t,psi,w/4) for z,t,psi,w in sites for _ in range(4)]
    split_evaluator = discrete(split)
    split_error = max(delta_matrix(evaluator(z)[0], split_evaluator(z)[0])
                      for z in z_values)
    f0 = force_midpoint(evaluator, breaks_for(sites))
    fsplit = force_midpoint(split_evaluator, breaks_for(split))
    require(split_error<1e-13 and abs(f0-fsplit)<1e-13,
            "site subdivision modifies physical response")
    report["fixed_weight_subdivision"] = {"matrix_error": split_error,
                                          "force_error": abs(f0-fsplit)}
    # Scale equivalence and independent rate calculation.
    c, G, beta = 1.7, .84, .63
    scaled = discrete(sites, amplitude=.25*c)
    rate_error = 0.
    for z in z_values:
        u,v,_ = invariants(evaluator(z)[0])
        up,vp,_ = invariants(scaled(z)[0])
        a = direct_rates(u,G*v,beta)
        b = direct_rates(up,G*vp/c**3,beta/c**2)
        rate_error = max(rate_error, *(abs(x-y) for x,y in zip(a,b)))
    base = force_midpoint(evaluator, breaks_for(sites),G=G,beta=beta)
    transformed = force_midpoint(scaled, breaks_for(sites),G=G/c**3,beta=beta/c**2)
    require(rate_error<1e-12 and abs(base-transformed)<1e-13,
            "parameter normalization equivalence")
    report["normalization_equivalence"] = {"rate_population_error":rate_error,
                                            "force_error":abs(base-transformed)}
    # Smooth, fixed density within two regions with different tags and axes.
    regions = [(-1.,0.,.7,.15,.0), (0.,1.,1.1,.52,.27)]
    exact = continuum(regions)
    # Integrate over the same padded physical region for all discretizations.
    exterior = [-17.,-1.,0.,1.,17.]
    target_f = force_midpoint(exact, exterior, dx=.004)
    continuum_rows = []
    for n in (4,8,16,32,64):
        quadrature = quadrature_sites(regions,n)
        approximation = discrete(quadrature)
        err = max(delta_matrix(exact(z)[0],approximation(z)[0]) for z in z_values)
        # Use same outer endpoints and split every genuine numerical kernel cusp.
        boundaries = sorted(set(exterior+[q[0] for q in quadrature]))
        estimated = force_midpoint(approximation,boundaries,dx=.015)
        continuum_rows.append({"cells_per_region":n,"total_weight":sum(q[3] for q in quadrature),
                               "maximum_matrix_error":err,
                               "force":estimated,"absolute_force_error":abs(estimated-target_f)})
    require(all(abs(row["total_weight"]-1.8)<1e-12 for row in continuum_rows),
            "fixed response weight must not grow with subdivision")
    require(continuum_rows[-1]["maximum_matrix_error"]<continuum_rows[0]["maximum_matrix_error"]/50,
            "continuum matrix refinement")
    require(abs(target_f)>1e-9 and continuum_rows[-1]["absolute_force_error"]<abs(target_f)*.01,
            "weighted continuum force refinement")
    report["continuum"] = {"exact_kernel_integral_force":target_f,"refinement":continuum_rows}
    # Compare the original unit-weight synthetic matched-profile example.
    scale = math.sqrt(24/5)
    profiles = [[-3,-1,-1,2,3],[-3,-2,1,1,3],
                [-3,-math.sqrt(3),0,math.sqrt(3),3]]
    rounded_reference = json.loads((ROOT/"results/verification.json").read_text())["checks"]["matched_profiles"]["cubic_force"]
    measured = []
    for profile in profiles:
        st = [(float(i-2),.2*(e/scale)**2,0.,1.) for i,e in enumerate(profile)]
        eval_h = discrete(st)
        mid = force_midpoint(eval_h,breaks_for(st),dx=.008)
        loop, ibp = force_loop(eval_h,-18.,18.)
        measured.append({"derivative_integral":mid,"p_dw":loop,
                         "w_dp_with_endpoint_correction":ibp,
                         "difference_pdw_wdp":abs(loop-ibp)})
        require(abs(loop-ibp)<1e-12 and abs(loop-mid)<1e-9,
                "independent derivative versus loop integration")
    require(all(abs(m["p_dw"]-r)<1e-9 for m,r in zip(measured,rounded_reference)),
            "original unit-weight calculation changed")
    require(abs(measured[0]["p_dw"]+measured[1]["p_dw"])<1e-11
            and abs(measured[2]["p_dw"])<1e-11, "mirror and symmetry null")
    report["unit_weight_profiles"] = measured
    # Far-field drive dissipation: check the exact positive background formula.
    delta,k0=.65,.82
    _,_,j=direct_rates(0.,0.,delta=delta,k0=k0)
    q=4*delta*j
    require(abs(q-4*delta*k0*math.sinh(delta))<1e-14 and q>0,
            "thermal background power in units of Theta")
    report["background_dissipation_per_Theta_per_center"] = q
    # For the stated stationary symmetric rate ansatz and fixed reference,
    # AM-GM bounds every nonzero-response dissipation by its zero-source value.
    # Test both drive signs, the gate-off case, and varied u and w.
    q_checks = 0
    max_excess = -math.inf
    min_excess = math.inf
    min_power = math.inf
    entropy_checks = 0
    min_sigma = math.inf
    identity_error = 0.
    stationary_entropy_error = 0.
    drive_off_nonstationary_sigma = 0.
    for u in (0., .1, 1., 5.):
        for w in (-4., -1., 0., 1., 4.):
            for beta in (-.4, 0., .8):
                for delta in (-1.2, 0., .65):
                    p_stat, summed, jplus = direct_rates(u, w, beta, delta, k0)
                    background = 4*delta*k0*math.sinh(delta)
                    lower = 4*k0*math.sqrt(math.cosh(delta)**2
                                            + math.sinh(beta*u)**2)
                    power = 4*delta*jplus  # divide physical power by Theta
                    excess = power-background
                    require(summed+1e-12 >= lower and power >= -1e-12
                            and excess <= 1e-12,
                            "stationary rate sum and background power bound")
                    max_excess = max(max_excess, excess)
                    min_excess = min(min_excess, excess)
                    min_power = min(min_power, power)
                    q_checks += 1
                    # Evaluate actual instantaneous probability currents; p
                    # need not be the instantaneous target under modulation.
                    for p_now in (.05,.2,.5,.8,.95,p_stat):
                        sigma = 0.
                        current_sum = 0.
                        entropy_flow = 0.
                        for channel in (-1,1):
                            kp = k0*math.exp(channel*beta*u+w/2+channel*delta)
                            km = k0*math.exp(channel*beta*u-w/2-channel*delta)
                            x, y = kp*(1-p_now), km*p_now
                            current = x-y
                            sigma += current*math.log(x/y)
                            current_sum += current
                            entropy_flow += current*(w+2*channel*delta)
                        d_entropy = current_sum*math.log((1-p_now)/p_now)
                        error = abs(sigma-(d_entropy+entropy_flow))
                        require(sigma >= -1e-12 and error <= 1e-11,
                                "nonstationary Markov entropy identity")
                        min_sigma = min(min_sigma, sigma)
                        identity_error = max(identity_error,error)
                        entropy_checks += 1
                        if p_now == p_stat:
                            stationary_entropy_error = max(
                                stationary_entropy_error,abs(sigma-power))
                            require(abs(sigma-power)<1e-11,
                                    "stationary entropy/power identity")
                        elif delta == 0:
                            drive_off_nonstationary_sigma = max(
                                drive_off_nonstationary_sigma,sigma)
    require(min_excess < -1e-3 and drive_off_nonstationary_sigma>0.,
            "exercise reduced stationary and finite-rate drive-off cases")
    report["stationary_background_bound"] = {
        "cases":q_checks,"max_excess_per_Theta":max_excess,
        "min_excess_per_Theta":min_excess,
        "min_stationary_power_per_Theta":min_power}
    report["nonstationary_entropy"] = {
        "cases":entropy_checks,"minimum_sigma_per_second":min_sigma,
        "maximum_identity_error":identity_error,
        "maximum_stationary_reduction_error":stationary_entropy_error,
        "example_max_sigma_at_zero_affinity":drive_off_nonstationary_sigma}
    # Explicit lag bound in a periodic analytic solution of the local
    # affine population equation (synthetic target; not a material law).
    rate, omega, amp = 2., .7, .2
    bound = amp*omega/rate
    lag = 0.
    for i in range(128):
        phase = 2*math.pi*i/128
        target = .5+amp*math.cos(phase)
        actual = .5+amp*(rate**2*math.cos(phase)
                         +rate*omega*math.sin(phase))/(rate**2+omega**2)
        lag=max(lag,abs(actual-target))
    require(lag <= bound+1e-14 and lag>0.,
            "local population lag bound")
    report["analytic_periodic_lag"] = {
        "max_sampled_absolute_lag":lag,"derivative_over_rate_bound":bound}
    # Counterexample to extending the all-phase quasistatic null to every
    # identical, time-asymmetric periodic waveform. Three equally long tag
    # levels are shifted by a third of a cycle; use full matrix integral at
    # a small source amplitude and compare the weak-limit analytic result.
    q_kernel=.5
    spacing=math.log(2.)
    amplitude=.075
    phase_pairs=[(0.,1.),(1.,2.),(2.,0.)]
    values=[]
    for a,b in phase_pairs:
        st=[(-spacing/2,a,0.,1.),(spacing/2,b,0.,1.)]
        values.append(force_midpoint(discrete(st,amplitude),breaks_for(st),dx=.005))
    mean=sum(values)/3
    coefficient=2*math.tanh(1.)*amplitude**5*q_kernel*(1-q_kernel)/(15*SQ6)
    expected=-11*coefficient/4
    require(mean < -1e-9 and abs(mean-expected)<abs(expected)*.01,
            "time-asymmetric waveform counterexample")
    report["quasistatic_time_asymmetric_waveform"] = {
        "pairs":phase_pairs,"normalized_forces":values,
        "cycle_average":mean,"leading_cycle_average":expected,
        "relative_difference":abs(mean-expected)/abs(expected)}
    report["status"] = "PASS"
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    main()
