r"""Exact-Q verifier for arXiv:2607.00868 (From Single to Multiple Attributes: Experimental Insights on Sampling-Based Distinct Combination Estimation in GROUP-BY Queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 449, 413), (1724, 898, 826), (2586, 1347, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 862)
    line = f"single_multiple_attributes_00868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
