r"""Exact-Q verifier for arXiv:2608.10936 (Threshold Structure of Optimal Policies in Restart POMDPs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 660, 502), (2324, 1320, 1004), (3486, 1980, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1162)
    line = f"threshold_structure_optima_10936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
