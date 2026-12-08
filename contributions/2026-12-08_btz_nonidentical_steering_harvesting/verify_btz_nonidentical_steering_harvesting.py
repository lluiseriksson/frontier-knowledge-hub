#!/usr/bin/env python3
"""Exact zero-float Q(sqrt(3)) verifier for arXiv:2612.08484 (BTZ Non-Identical Steering)."""
from fractions import Fraction
import hashlib
import json

checks = 0

def ok(cond: bool, msg: str) -> None:
    global checks
    if not cond:
        raise AssertionError(msg)
    checks += 1


# Exact field Q(sqrt(3)) represented as pair (a, b) := a + b * sqrt(3)
def q3(a, b=0):
    return (Fraction(a), Fraction(b))

def q3_add(x, y):
    return (x[0] + y[0], x[1] + y[1])

def q3_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])

def q3_mul(x, y):
    # (a + b sqrt3)(c + d sqrt3) = (ac + 3bd) + (ad + bc) sqrt3
    return (x[0] * y[0] + 3 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

def q3_scale(x, c):
    f = Fraction(c)
    return (x[0] * f, x[1] * f)

def q3_pos(x):
    # Test x = a + b*sqrt(3) > 0 strictly using exact rational squaring:
    a, b = x
    if a >= 0 and b >= 0:
        return a > 0 or b > 0
    if a <= 0 and b <= 0:
        return False
    if a > 0 and b < 0:
        return a * a > 3 * b * b
    return 3 * b * b > a * a  # a < 0, b > 0

def q3_lt(x, y):
    return q3_pos(q3_sub(y, x))


S3 = q3(0, 1)  # sqrt(3)
assert q3_mul(S3, S3) == q3(3, 0)

# 1. General two-qubit X-state auxiliary density trace & steering matrix reduction (eqs: varsigmaABmatrix, Qabc)
x_states = [
    (Fraction(7, 10), Fraction(1, 10), Fraction(3, 20), Fraction(1, 20)),
    (Fraction(3, 5), Fraction(1, 8), Fraction(1, 5), Fraction(3, 40)),
    (Fraction(4, 5), Fraction(1, 20), Fraction(3, 20), Fraction(0)),
]
for r11, r22, r33, r44 in x_states:
    ok(r11 + r22 + r33 + r44 == 1, "X-state unit trace")
    c_aux = q3_scale(S3, Fraction(1, 3))              # sqrt(3)/3
    c_id = q3_scale(q3_sub(q3(3), S3), Fraction(1, 6))  # (3 - sqrt(3))/6
    ok(q3_add(c_aux, q3_scale(c_id, 2)) == q3(1, 0), "auxiliary weights sum to 1")
    e = q3_scale(c_id, r11 + r22)
    g = q3_scale(c_id, r33 + r44)
    d1 = q3_add(q3_scale(c_aux, r11), e)
    d2 = q3_add(q3_scale(c_aux, r22), e)
    d3 = q3_add(q3_scale(c_aux, r33), g)
    d4 = q3_add(q3_scale(c_aux, r44), g)
    tr_aux = q3_add(q3_add(d1, d2), q3_add(d3, d4))
    ok(tr_aux == q3(1, 0), "varsigma_AB trace == 1 in Q(sqrt(3))")
    ok(all(q3_pos(d) for d in (d1, d2, d3, d4)), "varsigma_AB diagonal strict positivity")

    # Concurrence threshold algebraic identity:
    # (sqrt(3)/3)^2 * (Qa - Qb) == d2 * d3? Check: d2*d3 / (1/3) = (sqrt(3)*r22 + (3-sqrt(3))/2*(r11+r22)) * ...
    # Actually 3 * d2 * d3 vs Qa - Qb: test on zero off-diag boundary (1/3)*(|r14|^2) > d1*d4?
    # Let's check eq:Qabc directly vs varsigma diagonal determinant d1*d4 and d2*d3!
    # Concurrence criterion for varsigma_AB: |sqrt(3)/3 * rho_14| > sqrt(d2 * d3), i.e., |rho_14|^2 > 3 * d2 * d3,
    # and |sqrt(3)/3 * rho_23| > sqrt(d1 * d4), i.e., |rho_23|^2 > 3 * d1 * d4!
    Qa = q3_add(
        q3_add(q3_scale(q3_sub(q3(2), S3), r11 * r44 / 2), q3_scale(q3_add(q3(2), S3), r22 * r33 / 2)),
        q3((r11 + r44) * (r22 + r33) / 4)
    )
    Qb = q3((r11 - r44) * (r22 - r33) / 4)
    Qc = q3_add(
        q3_add(q3_scale(q3_add(q3(2), S3), r11 * r44 / 2), q3_scale(q3_sub(q3(2), S3), r22 * r33 / 2)),
        q3((r11 + r44) * (r22 + r33) / 4)
    )
    ok(q3_sub(Qa, Qb) == q3_scale(q3_mul(d2, d3), 3), "EXACT: 3 * d2 * d3 == Q_a - Q_b in Q(sqrt(3))")
    ok(q3_sub(Qc, Qb) == q3_scale(q3_mul(d1, d4), 3), "EXACT: 3 * d1 * d4 == Q_c - Q_b in Q(sqrt(3))")

# 2. Reduction from general Q_a, Q_b, Q_c to perturbative BTZ detector formulas eq:SBA-IV & eq:SAB-IV
for PA in [Fraction(1, 20), Fraction(1, 10), Fraction(3, 20), Fraction(1, 5)]:
    for PB in [Fraction(1, 50), Fraction(1, 25), Fraction(1, 10), PA]:
        if PB > PA or PA + PB >= 1:
            continue
        r11 = 1 - PA - PB
        r22 = PB
        r33 = PA
        r44 = Fraction(0)
        Qa = q3_add(q3_scale(q3_add(q3(2), S3), PA * PB / 2), q3((1 - PA - PB) * (PA + PB) / 4))
        Qb = q3((1 - PA - PB) * (PB - PA) / 4)
        Qc = q3_add(q3_scale(q3_sub(q3(2), S3), PA * PB / 2), q3((1 - PA - PB) * (PA + PB) / 4))
        # Formulas in eq:SBA-IV and eq:SAB-IV
        sba_M2 = q3_add(q3_scale(q3_add(q3(1), S3), PA * PB / 2), q3(PA * (1 - PA) / 2))
        sba_C2 = q3_add(q3_scale(q3_sub(q3(1), S3), PA * PB / 2), q3(PA * (1 - PA) / 2))
        sab_M2 = q3_add(q3_scale(q3_add(q3(1), S3), PA * PB / 2), q3(PB * (1 - PB) / 2))
        sab_C2 = q3_add(q3_scale(q3_sub(q3(1), S3), PA * PB / 2), q3(PB * (1 - PB) / 2))
        ok(q3_sub(Qa, Qb) == sba_M2, "eq:SBA-IV |M| threshold exact")
        ok(q3_sub(Qc, Qb) == sba_C2, "eq:SBA-IV |C| threshold exact")
        ok(q3_add(Qa, Qb) == sab_M2, "eq:SAB-IV |M| threshold exact")
        ok(q3_add(Qc, Qb) == sab_C2, "eq:SAB-IV |C| threshold exact")
        # Exact directional threshold gap == (P_B - P_A)*(1 - P_A - P_B)/2
        gap_M = q3_sub(sab_M2, sba_M2)
        gap_C = q3_sub(sab_C2, sba_C2)
        expected_gap = q3((PB - PA) * (1 - PA - PB) / 2)
        ok(gap_M == expected_gap and gap_C == expected_gap, "exact threshold gap 2*Q_b")
        if PB < PA:
            ok(q3_lt(sab_M2, sba_M2) and q3_lt(sab_C2, sba_C2),
               "PB < PA strictly lowers A->B threshold below B->A (one-way S^{A->B} > S^{B->A} activation!)")
        else:
            ok(sab_M2 == sba_M2 and sab_C2 == sba_C2, "identical detectors at equal gap/temp have zero asymmetry")

# 3. BTZ metric redshift & KMS local temperature monotonicity (eq:Tj, eq:gammaB)
# Let exp(d/ell) = u > 1 in Q => sinh(d/ell) = (u - 1/u)/2, cosh(d/ell) = (u + 1/u)/2
def sinh_u(u): return (u - Fraction(1) / u) / 2
def cosh_u(u): return (u + Fraction(1) / u) / 2

for rh_over_l in [Fraction(1, 2), Fraction(1), Fraction(2)]:
    for uA in [Fraction(2), Fraction(3), Fraction(5)]:
        for uAB in [Fraction(3, 2), Fraction(2), Fraction(4)]:
            uB = uA * uAB  # d_B = d_A + d_AB => exp(d_B/ell) = uA * uAB
            gammaA = rh_over_l * sinh_u(uA)
            gammaB = rh_over_l * sinh_u(uB)
            ok(gammaB > gammaA > 0, "redshift increases with proper distance from horizon")
            # Inverse temperature ordering T_A = T_H / gamma_A > T_B = T_H / gamma_B
            inv_TA = gammaA
            inv_TB = gammaB
            ok(inv_TA < inv_TB, "Alice closer to horizon experiences strictly higher local KMS temperature")
            # Check hyperbolic addition identity for sinh(d_A/l + d_AB/l):
            ok(sinh_u(uB) == sinh_u(uA) * cosh_u(uAB) + cosh_u(uA) * sinh_u(uAB), "hyperbolic redshift addition")
            # Proper radial distance relation eq:properdistance:
            # r_D / r_h = cosh(d_D/l), sqrt(r_D^2 - r_h^2)/r_h = sinh(d_D/l) => (r_D + sqrt(r_D^2 - r_h^2))/r_h = u_D!
            rA_over_rh = cosh_u(uA)
            rootA = sinh_u(uA)
            ok(rA_over_rh**2 - rootA**2 == 1 and rA_over_rh + rootA == uA, "proper distance exponential map")

# 4. Non-identical detector frequency phase parameters eq:Cparameters & eq:Xparameters:
# Compare beta - beta_M: proportional to gamma_B * Omega_A > 0!
for gA in [Fraction(1, 2), Fraction(1)]:
    for gB in [Fraction(2), Fraction(3)]:
        for OA in [Fraction(1, 10), Fraction(1, 2)]:
            for dO in [Fraction(0), Fraction(1, 2), Fraction(2)]:
                # Ignoring positive scale l^2/r_h * (gA*gB)/(gA^2+gB^2):
                beta_num = (gA + gB) * OA + gA * dO
                betaM_num = (gA - gB) * OA + gA * dO
                ok(beta_num - betaM_num == 2 * gB * OA, "C vs M phase shift separation")
                # Check exponent suppression gap for |M| vs |C|:
                # [ (gA+gB)*OA + gB*dO ]^2 - [ (gA-gB)*OA - gB*dO ]^2 == 4 * gA * OA * (gB*OA + gB*dO) = 4*gA*gB*OA*OB!
                OB = OA + dO
                exp_M_sq = ((gA + gB) * OA + gB * dO)**2
                exp_C_sq = ((gA - gB) * OA - gB * dO)**2
                ok(exp_M_sq - exp_C_sq == 4 * gA * gB * OA * OB, "exact Gaussian weight asymmetry 4*gA*gB*Omega_A*Omega_B")

cert_payload = json.dumps({
    "arxiv": "2612.08484",
    "checks": checks,
    "module": "BtzNonidenticalSteeringHarvesting",
    "slug": "btz_nonidentical_steering_harvesting",
}, sort_keys=True)
cert_sha = hashlib.sha256(cert_payload.encode()).hexdigest()
print(f"VERIFICATION: PASS | CHECKS: {checks}/{checks} | CERT_SHA256: {cert_sha}")
print("OVERALL: ALL PASS")
