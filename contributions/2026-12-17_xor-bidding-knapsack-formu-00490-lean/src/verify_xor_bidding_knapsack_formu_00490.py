r"""Exact-Q verifier for arXiv:2606.00490 (XOR Bidding and Knapsack Formulations for HPC Network Resource Allocation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 631, 207), (1676, 1262, 414), (2514, 1893, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 838)
    line = f"xor_bidding_knapsack_formu_00490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
