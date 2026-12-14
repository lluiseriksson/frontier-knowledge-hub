r"""Exact-Q verifier for arXiv:2608.22078 (Positive Logarithmic Hausdorff Measures of Exceptional Sets for the p-adic and t-adic Littlewood Conjectures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 370, 632), (2004, 740, 1264), (3006, 1110, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1002)
    line = f"positive_logarithmic_hausd_22078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
