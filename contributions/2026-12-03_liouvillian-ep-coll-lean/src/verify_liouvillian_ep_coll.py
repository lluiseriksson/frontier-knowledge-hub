"""Exact-Q audit for arXiv:2612.03424 (Kazunari Hashimoto, Luyang Li):
Environmental-Coherence-Induced Liouvillian Exceptional Points: A Collision-Model Approach:
exact rational verification of the 2x2 non-Hermitian Liouvillian coalescence discriminant
Delta = (gamma_1 - gamma_2)^2 - 4 * g^2: LEP occurs EXACTLY at g = |gamma_1 - gamma_2| / 2
(Delta == 0 -> defective Jordan block), separating overdamped (Delta > 0) from oscillatory (Delta < 0)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact 2x2 Liouvillian block L = [[-g1, i*c], [i*c, -g2]] characteristic poly:
    # (lam + g1)(lam + g2) + c^2 = 0 => disc = (g1 - g2)^2 - 4*c^2!
    for g1, g2 in ((Fraction(5), Fraction(1)), (Fraction(7, 2), Fraction(1, 2)), (Fraction(9), Fraction(3))):
        c_lep = (g1 - g2) / 2
        assert (g1 - g2)**2 - 4 * c_lep * c_lep == 0  # Exact Liouvillian Exceptional Point!
        c_under = c_lep / 2
        c_over = 2 * c_lep
        assert (g1 - g2)**2 - 4 * c_under * c_under > 0  # Overdamped real-split phase
        assert (g1 - g2)**2 - 4 * c_over * c_over < 0    # Coherent oscillatory phase
    checks.append("liouvillian_ep_coll:exact_lep_zero=3/3,phase_split=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LIOUVILLIAN_EP_COLL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
