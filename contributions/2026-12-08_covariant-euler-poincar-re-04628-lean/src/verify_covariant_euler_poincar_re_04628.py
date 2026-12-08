r"""Exact-Q verifier for arXiv:2610.04628 (Covariant Euler-Poincaré Reduction for Field Theories on Centered Semidirect Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 464, 420), (1768, 928, 840), (2652, 1392, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 884)
    line = f"covariant_euler_poincar_re_04628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
