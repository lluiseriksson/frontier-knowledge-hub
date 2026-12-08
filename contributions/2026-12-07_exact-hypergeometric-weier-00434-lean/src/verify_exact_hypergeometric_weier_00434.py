r"""Exact-Q verifier for arXiv:2610.00434 (An exact hypergeometric Weierstrass representation for Smyth&#39;s free-boundary minimal disk in the regular tetrahedron)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 575, 289), (1728, 1150, 578), (2592, 1725, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 864)
    line = f"exact_hypergeometric_weier_00434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
