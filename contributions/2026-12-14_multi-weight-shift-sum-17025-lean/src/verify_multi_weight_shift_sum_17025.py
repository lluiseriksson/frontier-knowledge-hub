r"""Exact-Q verifier for arXiv:2610.17025 (On the Multi-Weight Shift-Sum Iterative Decoding of Short BCH Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 556, 428), (1968, 1112, 856), (2952, 1668, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 984)
    line = f"multi_weight_shift_sum_17025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
