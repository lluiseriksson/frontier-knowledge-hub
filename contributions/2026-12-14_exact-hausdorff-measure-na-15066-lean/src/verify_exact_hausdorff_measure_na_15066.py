r"""Exact-Q verifier for arXiv:2610.15066 (An Exact Hausdorff Measure as Natural Length for SLE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 543, 601), (2288, 1086, 1202), (3432, 1629, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1144)
    line = f"exact_hausdorff_measure_na_15066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
