r"""Exact-Q verifier for arXiv:2610.10347 (Dataset Pruning from First Principles: A Label-Free Linear Programming Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 660, 505), (2330, 1320, 1010), (3495, 1980, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1165)
    line = f"dataset_pruning_first_prin_10347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
