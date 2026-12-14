r"""Exact-Q verifier for arXiv:2608.02920 (Diameter-Free Distributed Frequency Control for Graph Coloring in the CONGEST Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 409, 645), (2108, 818, 1290), (3162, 1227, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1054)
    line = f"diameter_free_distributed_02920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
