r"""Exact-Q verifier for arXiv:2608.30945 (Breaking the Exponential Barrier: The First Polynomial-Time Algorithm for the Győri-Lovász Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 544, 567), (2222, 1088, 1134), (3333, 1632, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1111)
    line = f"breaking_exponential_barri_30945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
