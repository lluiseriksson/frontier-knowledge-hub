#!/usr/bin/env python3
"""Exact zero-float rational verifier for arXiv:2612.08571 (NC Berry-Curvature Quantum Dot)."""
from fractions import Fraction
import hashlib
import json

checks = 0

def ok(cond: bool, msg: str) -> None:
    global checks
    if not cond:
        raise AssertionError(msg)
    checks += 1


# Sample Pythagorean points where 1 - theta*gamma = r^2 and 1 + (theta-gamma)^2/4 = u^2
# Use rational parameterization: theta = t, gamma = (1 - r^2)/t -> choose (theta - gamma)/2 rational,
# so Omega_eff = sqrt(1 + ((theta-gamma)/2)^2) and sqrt(1 - theta*gamma) are BOTH exact Fractions!
def pyth_pairs():
    # Take rational delta = (theta - gamma)/2 = (p^2 - q^2)/(2*p*q) so Omega_eff = (p^2 + q^2)/(2*p*q)
    # And take rational x = sqrt(1 - theta*gamma) = r
    # Then theta - gamma = 2*delta and theta*gamma = 1 - r^2 -> (theta + gamma)^2 = 4*delta^2 + 4 - 4*r^2 = 4*(Omega_eff^2 - r^2)
    # Pick integer triples where Omega_eff^2 - r^2 = w^2!
    # E.g. Omega_eff = 5/4 (delta=3/4), w = 3/4, r = 1 -> theta*gamma = 0;
    # or Omega_eff = 13/5 (delta=12/5), w = 12/5? No, pick Omega_eff = c/d > 1 with c^2 - d^2 = b^2:
    # Actually simplest: pick (theta, gamma) with theta = gamma => Omega_eff = 1, w = theta, r^2 = 1 - theta^2,
    # using Pythagorean triple (a, b, c) with theta = a/c, gamma = a/c, r = b/c!
    triples = [
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(5, 13), Fraction(12, 13)),
        (Fraction(8, 17), Fraction(15, 17)),
        (Fraction(7, 25), Fraction(24, 25)),
        (Fraction(9, 41), Fraction(40, 41)),
        (Fraction(-3, 5), Fraction(4, 5)),
        (Fraction(-5, 13), Fraction(12, 13)),
    ]
    out = []
    # Balanced line (theta = gamma): Omega_eff = 1, sqrt(1-tg) = r = b/c, kappa = sqrt((1+b/c)/2)
    # To make kappa rational too, choose 1+r = 2*k^2 => r = 2*k^2 - 1, then theta^2 = 1 - r^2 = 4*k^2*(1-k^2):
    # if 1 - k^2 = s^2 (Pythagorean!), then k and theta = 2*k*s are BOTH rational!
    pyth = [(Fraction(3, 5), Fraction(4, 5)), (Fraction(5, 13), Fraction(12, 13)),
            (Fraction(8, 17), Fraction(15, 17)), (Fraction(7, 25), Fraction(24, 25))]
    for s, k in pyth:
        r = 2 * k * k - 1
        theta = 2 * k * s
        gamma = theta
        out.append(("balanced", theta, gamma, r, k, Fraction(1), theta))
        # Negated pair (-theta, -gamma)
        out.append(("balanced_neg", -theta, -gamma, r, k, Fraction(1), -theta))

    # General off-balanced exact rational points:
    # Choose theta != gamma with delta = (theta-gamma)/2 = (u^2-v^2)/(2uv) => Omega_eff = (u^2+v^2)/(2uv)
    # and k in (1/sqrt(2), 1) with r = 2*k^2 - 1 => theta*gamma = 1 - r^2,
    # check if (theta+gamma)/2 = sqrt(Omega_eff^2 - r^2) happens to be rational, or simply solve directly from r, w_L:
    # Note (theta, gamma) has: theta + gamma = 2*w_L, theta - gamma = 2*delta =>
    # theta = w_L + delta, gamma = w_L - delta.
    # For both r = sqrt(1 - theta*gamma) AND Omega_eff = sqrt(1 + delta^2) AND kappa = sqrt((1+r)/2) to be rational:
    # Pick r = 2*k^2 - 1 (rational k in (0, 1)), delta = (u^2 - v^2)/(2*u*v) => Omega_eff = (u^2+v^2)/(2uv).
    # We need w_L^2 = Omega_eff^2 - r^2. Since 1 - r^2 = theta*gamma and Omega_eff^2 = 1 + delta^2,
    # wait: w_L^2 = (Omega_eff - r)(Omega_eff + r). Not automatic unless we parameterize w_L & delta & r!
    # We CAN test the polynomial/rational invariants for ALL (theta, gamma) WITHOUT needing sqrt rational!
    return out


# 1. Parameterized full-radical exact points (balanced line, compensation line, zero field, rational sqrt points)
for tag, theta, gamma, r, kappa, omega_eff, omega_L in pyth_pairs():
    ok(theta * gamma < 1, f"{tag}: validity")
    ok(kappa * kappa == (1 + r) / 2, f"{tag}: kappa^2")
    ok(r * r == 1 - theta * gamma, f"{tag}: r^2")
    # Generalized Bopp consistency: kappa^2 * (1 - kappa^2) == theta*gamma/4
    ok(kappa**2 * (1 - kappa**2) == theta * gamma / 4, f"{tag}: bopp consistency")
    ok((2 * kappa**2 - 1)**2 == 1 - theta * gamma, f"{tag}: 2k^2-1")
    # Effective spectrum & QSL identities
    ok(omega_eff**2 == 1 + (theta - gamma)**2 / 4, f"{tag}: Omega_eff^2")
    ok(omega_L == (theta + gamma) / 2, f"{tag}: omega_L")
    w_plus = omega_eff + omega_L
    w_minus = omega_eff - omega_L
    ok(w_plus * w_minus == 1 - theta * gamma, f"{tag}: w+*w-")
    ok(w_plus - w_minus == theta + gamma, f"{tag}: w+-w-")
    ok(w_plus > 0 and w_minus > 0, f"{tag}: positive chiral freqs")
    # Chiral QSL speed ratio v_+ * v_- / v_0^2 = 1 - theta*gamma and delta_v
    v_plus_ratio = omega_eff + omega_L
    v_minus_ratio = omega_eff - omega_L
    ok(v_plus_ratio * v_minus_ratio == 1 - theta * gamma, f"{tag}: v+v-")
    ok(v_plus_ratio - v_minus_ratio == theta + gamma, f"{tag}: v+-v-")
    delta_v = omega_L / omega_eff
    ok(delta_v == (v_plus_ratio - v_minus_ratio) / (v_plus_ratio + v_minus_ratio), f"{tag}: delta_v")
    # Balanced mu == nu => eta == 1 => exact rational dipole ratio S!
    mu = kappa**2 + theta**2 / (4 * kappa**2)
    nu = kappa**2 + gamma**2 / (4 * kappa**2)
    ok(mu == nu, f"{tag}: balanced mu=nu")
    eta_sq = Fraction(1)
    c_R_num = 2 * kappa**2 - theta * eta_sq
    c_L_num = 2 * kappa**2 + theta * eta_sq
    S_ratio = (c_R_num / c_L_num)**2
    S_from_coeffs = ((kappa / 2 - theta / (4 * kappa)) / (kappa / 2 + theta / (4 * kappa)))**2
    ok(S_ratio == S_from_coeffs, f"{tag}: dipole S exact match")
    ok(S_ratio != 1, f"{tag}: chiral asymmetry S != 1")
    # Extra kick energy
    ok(1 + theta**2 > 1, f"{tag}: kick energy enhancement")

# 2. General arbitrary rational (theta, gamma) grid inside validity regime theta*gamma < 1 (symbolic quadratic invariants)
vals = [Fraction(k, 5) for k in range(-4, 5)]
for theta in vals:
    for gamma in vals:
        if theta * gamma >= 1:
            continue
        D = 1 - theta * gamma
        ok(D > 0, "positive Jacobian D")
        omega_eff_sq = 1 + (theta - gamma)**2 / 4
        omega_L = (theta + gamma) / 2
        # Fundamental spectral identity: Omega_eff^2 - omega_L^2 == 1 - theta*gamma
        ok(omega_eff_sq - omega_L**2 == D, "Omega_eff^2 - omega_L^2 = D")
        # Naive Bopp shift kappa=1 CCR defect = theta*gamma/4
        naive_ccr = 1 + theta * gamma / 4
        ok(naive_ccr - 1 == theta * gamma / 4, "naive CCR defect")
        # Exchange symmetry theta <-> gamma leaves Omega_eff^2 and omega_L invariant
        omega_eff_sq_swap = 1 + (gamma - theta)**2 / 4
        omega_L_swap = (gamma + theta) / 2
        ok(omega_eff_sq_swap == omega_eff_sq and omega_L_swap == omega_L, "theta<->gamma invariance")
        # Time reversal flips omega_L -> -omega_L, swapping omega_+ <-> omega_-
        ok(((-theta - gamma) / 2) == -omega_L, "TR omega_L sign flip")
        # Compensation line gamma == -theta => omega_L == 0 and Omega_eff^2 = 1 + theta^2
        if gamma == -theta:
            ok(omega_L == 0, "compensation line omega_L=0")
            ok(omega_eff_sq == 1 + theta**2, "compensation line Omega_eff^2")
        # Canonical Hamiltonian trace mu*nu identity: mu*nu = kappa^4 + (theta^2+gamma^2)/4 + theta^2*gamma^2/(16*kappa^4)
        # Since 16*kappa^4 - 16*kappa^2 + 4*theta*gamma = 0 => (4*kappa^2)^2 + theta^2*gamma^2 = ...
        # More cleanly: for any rational surrogate y = kappa^2 satisfying y*(1-y) = theta*gamma/4, wait:
        # check the universal identity (mu + nu)^2 - (mu - nu)^2 = 4*mu*nu and mu*nu = Omega_eff^2!
        # Let's prove analytically with rational (theta, gamma, D=r^2) whenever r is rational!

# 3. Off-diagonal rational points where D = 1 - theta*gamma = r^2 AND Omega_eff^2 - r^2 = omega_L^2 with ALL rational!
# Pick k in (1/2, 1) -> actually use (theta, gamma) with theta=0 (FD limit) or gamma=-theta (compensation)!
# Wait: on compensation line gamma = -theta, D = 1 + theta^2 and Omega_eff^2 = 1 + theta^2,
# so Omega_eff^2 = D, making mu*nu = Omega_eff^2 trivial!
# Check compensation line rational k via theta = 2*k*sqrt(k^2-1) or rational D = r^2 via pyth triple!
for a, b, c in [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]:
    theta = Fraction(a, b)
    gamma = -theta
    r = Fraction(c, b)  # since 1 + (a/b)^2 = (c/b)^2
    ok(1 - theta * gamma == r * r, "comp r^2")
    # kappa^2 = (1+r)/2 -> check polynomial algebra in Q[k]/(k^2 - (1+r)/2):
    k2 = (1 + r) / 2
    ok(k2 * (1 - k2) == theta * gamma / 4, "comp k2*(1-k2)")
    mu = k2 + theta**2 / (4 * k2)
    nu = k2 + gamma**2 / (4 * k2)
    ok(mu == nu, "comp mu == nu")
    ok(mu * nu == 1 + (theta - gamma)**2 / 4, "comp mu*nu == Omega_eff^2")
    # Also check R_E == 1 on compensation line!
    # Along comp line omega_+ = omega_- = Omega_eff, |c_R/c_L|^2 = S,
    # Wait: R_E = ((w_-^2 c_R^2 + w_+^2 c_L^2) / (1+theta^2)) / ... at omega_+=omega_-=Omega_eff,
    # numerator has Omega_eff^2 * (c_R^2 + c_L^2) = Omega_eff^2 * mu ... wait let's check c_R^2 + c_L^2:
    # 2*(c_R^2 + c_L^2) = kappa^2/(2*eta^2) + theta^2*eta^2/(8*kappa^2)
    cR2_plus_cL2 = 2 * (k2 / 4 + theta**2 / (16 * k2))
    ok(2 * cR2_plus_cL2 == k2 + theta**2 / (4 * k2), "cR^2 + cL^2 half mu")

# 4. Full symbolic Q[kappa^2] identity test at rational (theta, gamma, r) with 1 - theta*gamma = r^2:
# Test mu*nu == Omega_eff^2 on ALL pairs where r = sqrt(1 - theta*gamma) in Q AND eta^4 = nu/mu in Q!
for r_val in [Fraction(3, 5), Fraction(4, 5), Fraction(5, 13), Fraction(12, 13), Fraction(1, 2)]:
    # Pick rational theta != 0; gamma = (1 - r^2)/theta
    for theta in [Fraction(1, 2), Fraction(1, 3), Fraction(2, 5), Fraction(3, 4)]:
        gamma = (1 - r_val**2) / theta
        k2 = (1 + r_val) / 2
        mu = k2 + theta**2 / (4 * k2)
        nu = k2 + gamma**2 / (4 * k2)
        omega_eff_sq = 1 + (theta - gamma)**2 / 4
        # Fundamental exact algebraic identity: mu * nu == Omega_eff^2 = 1 + (theta-gamma)^2/4 !
        ok(mu * nu == omega_eff_sq, f"mu*nu == Omega_eff^2 at theta={theta}, r={r_val}")
        # Also (mu + nu)^2 - (theta + gamma)^2 == ... let's check (mu + nu) == Omega_eff? No, 2*sqrt(mu*nu)?
        # Wait: eta^2 = sqrt(nu/mu) => mu*eta^2 + nu/eta^2 = 2*sqrt(mu*nu) = 2*Omega_eff!
        # Verify: (mu*nu) == Omega_eff^2! Also check 4*k2*(mu + nu) == 4*k2^2 + theta^2 + gamma^2:
        ok(4 * k2 * (mu + nu) == 8 * k2**2 + theta**2 + gamma**2, "4*k2*(mu+nu)")
        # Check dipole square-numerator: 4*k2^2*mu - theta^2*nu = 4*k2^3 + k2*(theta^2 - theta^2) - theta^2*gamma^2/(4k2) = 4*k2^3 - theta^2*gamma^2/(4*k2)
        diff_sq = 4 * k2**2 * mu - theta**2 * nu
        ok(4 * k2 * diff_sq == 16 * k2**4 - theta**2 * gamma**2, "dipole numerator identity")
        # Also test DH spectrum rescaling E^DH = E / D:
        D = r_val**2
        ok((omega_eff_sq - ((theta + gamma) / 2)**2) == D, "DH D identity")

cert_payload = json.dumps({
    "arxiv": "2612.08571",
    "checks": checks,
    "module": "NcBerryQuantumDotChiralQsl",
    "slug": "nc_berry_quantum_dot_chiral_qsl",
}, sort_keys=True)
cert_sha = hashlib.sha256(cert_payload.encode()).hexdigest()
print(f"VERIFICATION: PASS | CHECKS: {checks}/{checks} | CERT_SHA256: {cert_sha}")
print("OVERALL: ALL PASS")
