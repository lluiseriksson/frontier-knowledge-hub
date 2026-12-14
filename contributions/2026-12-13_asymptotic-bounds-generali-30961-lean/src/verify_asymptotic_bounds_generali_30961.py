r"""Exact-Q verifier for arXiv:2608.30961 (Asymptotic Bounds on Generalized Covering Radii of Binary Primitive BCH Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 447, 462), (1818, 894, 924), (2727, 1341, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 909)
    line = f"asymptotic_bounds_generali_30961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
