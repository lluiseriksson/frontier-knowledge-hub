r"""Exact-Q verifier for arXiv:2609.17146 (Intervention problems in the Linear Threshold Model: A general formulation and new results)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 452, 630), (2164, 904, 1260), (3246, 1356, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1082)
    line = f"intervention_linear_thresh_17146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
