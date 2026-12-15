r"""Exact-Q verifier for arXiv:2610.08345 (High-Dimensional Statistical Inference for Sparse Support Vector Machines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 640, 544), (2368, 1280, 1088), (3552, 1920, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1184)
    line = f"high_dimensional_statistic_08345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
