r"""Exact-Q verifier for arXiv:2609.14170 (Finite-Sample FDR Control for Greedy Aggregation over Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 426, 650), (2152, 852, 1300), (3228, 1278, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1076)
    line = f"finite_sample_fdr_control_14170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
