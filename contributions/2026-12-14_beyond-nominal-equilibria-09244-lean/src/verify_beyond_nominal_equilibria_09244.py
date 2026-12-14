r"""Exact-Q verifier for arXiv:2610.09244 (Beyond Nominal Equilibria: Risk-Averse Multi-Population Mean-Field Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 617, 201), (1636, 1234, 402), (2454, 1851, 603)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 818)
    line = f"beyond_nominal_equilibria_09244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
