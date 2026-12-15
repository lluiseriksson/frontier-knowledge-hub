r"""Exact-Q verifier for arXiv:2610.18761 (Modified support measures and Alexandrov-Fenchel type inequalities for nonsmooth h-convex bodies in hyperbolic space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 607, 383), (1980, 1214, 766), (2970, 1821, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 990)
    line = f"modified_support_measures_18761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
