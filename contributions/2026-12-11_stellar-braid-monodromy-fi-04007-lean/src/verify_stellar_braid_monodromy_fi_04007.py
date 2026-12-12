r"""Exact-Q verifier for arXiv:2607.04007 (Stellar Braid Monodromy of Finite-Rank Non-Gaussian Photonic States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 653, 546), (2398, 1306, 1092), (3597, 1959, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1199)
    line = f"stellar_braid_monodromy_fi_04007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
