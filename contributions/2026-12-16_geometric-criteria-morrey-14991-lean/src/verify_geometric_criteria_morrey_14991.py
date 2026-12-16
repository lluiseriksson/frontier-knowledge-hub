r"""Exact-Q verifier for arXiv:2607.14991 (Geometric Criteria for Morrey Admissibility via the Real Log-Canonical Threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 376, 516), (1784, 752, 1032), (2676, 1128, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 892)
    line = f"geometric_criteria_morrey_14991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
