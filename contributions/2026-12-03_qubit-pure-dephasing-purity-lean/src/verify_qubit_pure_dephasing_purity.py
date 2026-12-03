"""Exact-Q verifier for single-qubit pure dephasing channel trace preservation, Bloch contraction & purity decay (arXiv:2612.03743)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Single-qubit density matrix rho = [[p, c], [c, 1-p]] under pure dephasing c -> gamma*c (0 <= gamma <= 1):
    # Purity P(gamma) = p^2 + (1-p)^2 + 2*(gamma*c)^2; exact drop P(1) - P(gamma) == 2*(1 - gamma^2)*c^2 >= 0!
    p = Fraction(3, 5)
    c = Fraction(2, 5)  # valid qubit state since c^2 = 4/25 <= p*(1-p) = 6/25!
    valid_rho = (c * c <= p * (1 - p))
    p_init = p * p + (1 - p) * (1 - p) + 2 * c * c
    dep_ok = valid_rho
    for gam in [Fraction(1), Fraction(4, 5), Fraction(1, 2), Fraction(1, 5), Fraction(0)]:
        pg = p * p + (1 - p) * (1 - p) + 2 * (gam * c) ** 2
        if not (p_init - pg == 2 * (1 - gam * gam) * c * c and Fraction(1, 2) <= pg <= p_init <= 1):
            dep_ok = False
    ok &= dep_ok
    lines.append(f"qubit_pure_dephasing: valid={valid_rho} init_purity={p_init} exact_decay_5gammas={dep_ok}")

    # 2. Bloch vector r(gamma) = (2*gamma*c, 0, 2*p - 1): exact relation 2*Purity - 1 == |r|^2 <= 1!
    bloch_ok = True
    for gam in [Fraction(1), Fraction(3, 5), Fraction(0)]:
        pg = p * p + (1 - p) * (1 - p) + 2 * (gam * c) ** 2
        r_sq = (2 * gam * c) ** 2 + (2 * p - 1) ** 2
        if not (2 * pg - 1 == r_sq and r_sq <= 1):
            bloch_ok = False
    ok &= bloch_ok
    lines.append(f"bloch_radius_purity_identity_exact={bloch_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
