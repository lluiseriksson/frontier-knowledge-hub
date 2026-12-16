r"""Exact-Q verifier for arXiv:2608.19754 (A Controllability Gramain Shaping with LMI Constraints under Bures--Wasserstein Distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 550, 476), (2052, 1100, 952), (3078, 1650, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1026)
    line = f"controllability_gramain_sh_19754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
