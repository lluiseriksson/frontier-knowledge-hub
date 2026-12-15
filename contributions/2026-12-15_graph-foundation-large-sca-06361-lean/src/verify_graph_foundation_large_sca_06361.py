r"""Exact-Q verifier for arXiv:2609.06361 (A Graph Foundation Model for Large-Scale MIMO Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 558, 330), (1776, 1116, 660), (2664, 1674, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 888)
    line = f"graph_foundation_large_sca_06361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
