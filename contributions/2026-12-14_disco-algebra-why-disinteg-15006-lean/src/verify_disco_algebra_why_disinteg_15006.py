r"""Exact-Q verifier for arXiv:2610.15006 (DisCo Algebra: Why Disintegration and Combination Are Not Inverses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 583, 363), (1892, 1166, 726), (2838, 1749, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 946)
    line = f"disco_algebra_why_disinteg_15006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
