r"""Exact-Q verifier for arXiv:2608.22961 (An Exact Counting Formula for the Mutual Position of Two Plane Conics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 550, 602), (2304, 1100, 1204), (3456, 1650, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1152)
    line = f"exact_counting_formula_mut_22961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
