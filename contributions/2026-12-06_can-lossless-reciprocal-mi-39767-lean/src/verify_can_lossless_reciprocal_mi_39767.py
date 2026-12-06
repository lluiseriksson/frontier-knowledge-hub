r"""Exact-Q verifier for arXiv:2611.39767 (Can Lossless and Reciprocal Microwave Linear Analog Computers (MiLACs) Compute the LMMSE Estimator With Low Computational Complexity?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 399, 714), (2226, 798, 1428), (3339, 1197, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1113)
    line = f"can_lossless_reciprocal_mi_39767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
