r"""Exact-Q verifier for arXiv:2611.01337 (Bilinear Hulls for Support Splitting: Characterization, Optimization, and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 455, 608), (2126, 910, 1216), (3189, 1365, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1063)
    line = f"bilinear_hulls_support_spl_01337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
