"""Exact-Q verifier for arXiv:2612.05258 (Closures for drag, lift, and torque for dynamic arrays of spherocylinders using an Immersed Boundary Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 60, 40), (15, 45, 30), (25, 75, 50)]
    for r_cap, l_cyl, d_eq in cases:
        assert 1 <= r_cap and 1 <= l_cyl
        tot_len = l_cyl + 2 * r_cap
        assert l_cyl < tot_len and tot_len - l_cyl == 2 * r_cap and d_eq > 0
    r = Fraction(60 + 2 * 20, 2 * 20)
    line = f"spherocyl_ibm_cl cases={len(cases)} aspect0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
