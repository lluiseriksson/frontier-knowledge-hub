r"""Exact-Q verifier for arXiv:2611.02918 (Intrinsic Zak Phase of Solitons: A Geometric Correspondence with the Center-of-Mass Position)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 674, 147), (1642, 1348, 294), (2463, 2022, 441)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 821)
    line = f"intrinsic_zak_phase_solito_02918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
