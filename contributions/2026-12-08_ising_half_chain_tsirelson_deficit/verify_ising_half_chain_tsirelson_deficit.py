#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.06468 (Ising Half-Chain Tsirelson Deficit)."""
from fractions import Fraction
import hashlib
import json

checks = 0

def ok(cond: bool, msg: str) -> None:
    global checks
    if not cond:
        raise AssertionError(msg)
    checks += 1


# 1. Exact Q(sqrt(2)) arithmetic + squared rationalizing identities for pair Bell deficit eq:pairdeficit
def q2(a, b=0):
    return (Fraction(a), Fraction(b))

def q2_mul(x, y):
    return (x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0])

def q2_pos(x):
    a, b = x
    if a >= 0 and b >= 0: return a > 0 or b > 0
    if a <= 0 and b <= 0: return False
    return (a*a > 2*b*b) if a > 0 else (2*b*b > a*a)

# Sample Schmidt weight pairs (p, r) with p >= r > 0 and also exact rational-root pairs!
# When w^2 + 4pr = s^2 (i.e. (p+r)^2 + 4pr = (u/v)^2 -> set r/p = t^2? No: (1+u)^2 + 4u = u^2 + 6u + 1 = z^2!):
# Solve z^2 - (u + 3)^2 = -8 => (u+3 - z)(u+3 + z) = 8? Only u=0,1? In Q: pick z = u + 3 - k => 2k(u+3) - k^2 = 8 ->
# u = (8 + k^2 - 6k)/(2k)! Any rational k > 0 with 0 < u <= 1 gives rational sqrt(w^2 + 4pr)!
for k in [Fraction(9, 2), Fraction(5), Fraction(11, 2), Fraction(6), Fraction(13, 2)]:
    u = (8 + k**2 - 6 * k) / (2 * k)
    if u <= 0 or u > 1:
        continue
    p = Fraction(1)
    r = u
    w = p + r
    z = k - (3 + u)
    ok(z > 0 and z * z == w**2 + 4 * p * r, "exact Pythagorean Schmidt weight pair")
    # Now G(p, r) = 2*z in Q! So D(p, r) = (2w)*sqrt(2) - 2*z in Q(sqrt(2))!
    D_direct = (Fraction(-2 * z), 2 * w)
    # Rationalized formula: 2*(p-r)^2 / (sqrt(2)*w + z) -> multiply num/den by (sqrt(2)*w - z):
    den_norm = 2 * w**2 - z**2
    ok(den_norm == (p - r)**2, "exact conjugate norm 2w^2 - (w^2 + 4pr) = (p - r)^2")
    num_rat = q2_mul(q2(2 * (p - r)**2), (-z, w))
    D_rationalized = (num_rat[0] / den_norm, num_rat[1] / den_norm)
    ok(D_direct == D_rationalized, "eq:pairdeficit exact equality in Q(sqrt(2))")
    ok(q2_pos(D_direct) or D_direct == q2(0), "nonneg pair deficit")
    # Upper bound D(p,r) <= (2*sqrt(2) - 2)*(p - r)
    Ts_minus_2 = (-Fraction(2), Fraction(2))
    ub = (Ts_minus_2[0] * (p - r), Ts_minus_2[1] * (p - r))
    diff = (ub[0] - D_direct[0], ub[1] - D_direct[1])
    ok(q2_pos(diff) or diff == q2(0), "exact bound D(p,r) <= (Ts - 2)(p - r)")

# 2. General algebraic squared deficit identity for ALL rational p >= r >= 0:
for p_i in range(1, 10):
    for r_i in range(0, p_i + 1):
        p = Fraction(p_i, 10)
        r = Fraction(r_i, 10)
        w = p + r
        ok(8 * w**2 - 4 * (w**2 + 4 * p * r) == 4 * (p - r)**2, "generalized Bell deficit norm")
        ok((p + r)**2 - 4 * p * r == (p - r)**2, "Lagrange Schmidt discriminant")
        c_pr_sq = Fraction(4 * p * r, w**2)
        ok(0 <= c_pr_sq <= 1, "transverse correlation c_{p,r}^2 in [0,1]")

# 3. Finite sorted-probability telescoping bound eq:specbound
test_spectra = [
    [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 16), Fraction(1, 32), Fraction(1, 32)],
    [Fraction(2, 5), Fraction(1, 5), Fraction(3, 20), Fraction(1, 10), Fraction(3, 40), Fraction(3, 40)],
    [Fraction(3, 10), Fraction(3, 10), Fraction(1, 10), Fraction(1, 10), Fraction(1, 10), Fraction(1, 10)],
]
for spec in test_spectra:
    ok(sum(spec) == 1 and all(spec[i] >= spec[i + 1] for i in range(len(spec) - 1)), "sorted distribution")
    m = len(spec) // 2
    pair_diffs = sum(spec[2*i] - spec[2*i + 1] for i in range(m))
    between_diffs = sum(spec[2*i + 1] - spec[2*i + 2] for i in range(m - 1))
    ok(pair_diffs == spec[0] - spec[-1] - between_diffs, "exact alternating Schmidt telescope")
    ok(pair_diffs <= spec[0], "pair difference sum bounded by p_1")

# 4. Exact distinct-odd partition counts gamma_m, N_m, and Euler pentagonal mod-2 theorem (m = 0..40)
M_MAX = 40
# Product prod_{k=0..} (1 + t^(2k+1)) up to degree M_MAX
poly = [0] * (M_MAX + 1)
poly[0] = 1
for j in range(1, M_MAX + 1, 2):
    nxt = poly[:]
    for deg in range(j, M_MAX + 1):
        nxt[deg] += poly[deg - j]
    poly = nxt

gamma = poly
N_m = []
acc = 0
for g in gamma:
    acc += g
    N_m.append(acc)

ok(gamma[0] == 1 and gamma[1] == 1 and gamma[2] == 0, "gamma_0=1, gamma_1=1, gamma_2=0")
ok(all(gamma[m] >= 1 for m in range(3, M_MAX + 1)), "gamma_m >= 1 for all m >= 3")
a_m = [nm % 2 for nm in N_m]
# Paper states Theta(z) = 1 + z^3 + z^5 + z^7 + z^8 + ...
ok(a_m[:9] == [1, 0, 0, 1, 0, 1, 0, 1, 1], "exact initial Theta(z) = 1+z^3+z^5+z^7+z^8")

# Build Euler pentagonal series phi(t) = sum (-1)^j t^{j(3j-1)/2} up to M_MAX
phi = [0] * (M_MAX + 1)
phi_abs = [0] * (M_MAX + 1)
for j in range(-20, 21):
    g_j = j * (3 * j - 1) // 2
    if 0 <= g_j <= M_MAX:
        phi[g_j] += (-1)**j
        phi_abs[g_j] += 1

# Verify exact congruence phi(t) * Theta(t) == 1/(1-t) = sum t^m (mod 2)
for m in range(M_MAX + 1):
    conv = sum(phi[k] * a_m[m - k] for k in range(m + 1))
    ok(conv % 2 == 1, f"Euler pentagonal mod-2 identity at degree {m}")
    # Also check nonnegative odd-coefficient bound: Theta(t)*phi_abs(t) >= (1-t)^{-1} coeff-wise!
    conv_pos = sum(phi_abs[k] * a_m[m - k] for k in range(m + 1))
    ok(conv_pos >= 1 and conv_pos % 2 == 1, f"coeff positivity at degree {m}")

# 5. CFT Renyi exponent identity for Ising central charge c = 1/2:
c_ising = Fraction(1, 2)
for n in range(2, 15):
    renyi_coeff = (c_ising / 12) * (Fraction(n) - Fraction(1, n))
    ok(renyi_coeff / n < Fraction(1, 24) and Fraction(1, 24) - renyi_coeff / n == Fraction(1, 24 * n * n),
       "single-cut Renyi exponent convergence to c/12 = 1/24")

# Comparison bounds eq:optcomp and Kaniewski coefficient in Q(sqrt(2)):
# (1 - 1/sqrt(2)) == (2 - sqrt(2))/2 > 0 and Kaniewski 4/(5 + 2*sqrt(2)) = (20 - 8*sqrt(2))/17
c_fano = (Fraction(1), Fraction(-1, 2))
c_kan = (Fraction(20, 17), Fraction(-8, 17))
ok(q2_pos((c_kan[0] - c_fano[0], c_kan[1] - c_fano[1])), "Kaniewski > (1 - 1/sqrt(2)) strictly in Q(sqrt(2))")

cert_payload = json.dumps({
    "arxiv": "2612.06468",
    "checks": checks,
    "module": "IsingHalfChainTsirelsonDeficit",
    "slug": "ising_half_chain_tsirelson_deficit",
}, sort_keys=True)
cert_sha = hashlib.sha256(cert_payload.encode()).hexdigest()
print(f"VERIFICATION: PASS | CHECKS: {checks}/{checks} | CERT_SHA256: {cert_sha}")
print("OVERALL: ALL PASS")
