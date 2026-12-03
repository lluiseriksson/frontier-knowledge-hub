"""Exact-Q verifier for planar Swift-Hohenberg nu=8/5 hexagonal resonance & fold thresholds (arXiv:2612.04282)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Planar Swift-Hohenberg quadratic coefficient nu = 8/5 (exact value fixed in arXiv:2612.04282)
    # 1D amplitude mu*A - nu*A^2 + A^3 = 0 -> saddle-node fold at mu_1d = nu^2 / 4 = 16/25, A_fold = nu/2 = 4/5
    # Hexagonal 3-mode amplitude mu*A - 2*nu*A^2 + 15*A^3 = 0 -> fold at mu_hex = nu^2 / 15 = 64/375, A_hex = nu/15 = 8/75
    nu = Fraction(8, 5)
    mu_1d = nu * nu / 4
    a_1d = nu / 2
    mu_hex = nu * nu / 15
    a_hex = nu / 15

    # Verify exact stationary equation & zero derivative (fold condition) at both saddle-nodes
    eq_1d = mu_1d * a_1d - nu * a_1d * a_1d + a_1d ** 3
    der_1d = mu_1d - 2 * nu * a_1d + 3 * a_1d * a_1d
    eq_hex = mu_hex * a_hex - 2 * nu * a_hex * a_hex + 15 * a_hex ** 3
    der_hex = mu_hex - 4 * nu * a_hex + 45 * a_hex * a_hex

    fold_ok = (
        mu_1d == Fraction(16, 25) and eq_1d == 0 and der_1d == 0 and
        mu_hex == Fraction(64, 375) and eq_hex == 0 and der_hex == 0 and
        mu_hex < mu_1d
    )
    ok &= fold_ok
    lines.append(f"nu={nu}: mu_1d={mu_1d} (A={a_1d}) mu_hex={mu_hex} (A={a_hex}) folds_exact={fold_ok}")

    # 2. Exact Eisenstein-integer hexagonal resonant triad k1 + k2 + k3 = 0 with |k_j|^2 = 1 in Q(sqrt(-3))
    # Represent a + b*omega where omega^2 + omega + 1 = 0; norm N(a + b*omega) = a^2 - a*b + b^2
    # Triad: k1 = (1, 0), k2 = (0, 1), k3 = (-1, -1) -> sum = (0, 0), all norms = 1, pairwise dot = -1/2
    triad = [(1, 0), (0, 1), (-1, -1)]
    eis_norm = lambda p: p[0] * p[0] - p[0] * p[1] + p[1] * p[1]
    eis_dot = lambda p, q: Fraction(2 * p[0] * q[0] - p[0] * q[1] - p[1] * q[0] + 2 * p[1] * q[1], 2)
    triad_sum = (sum(p[0] for p in triad), sum(p[1] for p in triad))
    norms_ok = all(eis_norm(p) == 1 for p in triad)
    dots_ok = all(eis_dot(triad[i], triad[j]) == Fraction(-1, 2) for i in range(3) for j in range(3) if i != j)
    hex_ok = (triad_sum == (0, 0) and norms_ok and dots_ok)
    ok &= hex_ok
    lines.append(f"eisenstein_hex_triad: sum={triad_sum} unit_norms={norms_ok} mutual_dot_neg_half={dots_ok}")

    # 3. Swift-Hohenberg linear symbol L(k) = (1 - |k|^2)^2 vanishes identically on critical ring |k|^2 = 1
    sym_ok = all((1 - eis_norm(p)) ** 2 == 0 for p in triad)
    ok &= sym_ok
    lines.append(f"sh_linear_symbol_vanishes_on_hex_triad={sym_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
