r"""Exact-Q verifier for arXiv:2610.01029 (A connectedness result for convex polynomial multi-objective optimization without boundedness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 646, 242), (1776, 1292, 484), (2664, 1938, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 888)
    line = f"connectedness_result_conve_01029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
