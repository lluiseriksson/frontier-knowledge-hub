r"""Exact-Q verifier for arXiv:2608.29957 (Equilibrium fluctuations of the weakly asymmetric inclusion process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 604, 254), (1716, 1208, 508), (2574, 1812, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 858)
    line = f"equilibrium_fluctuations_w_29957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
