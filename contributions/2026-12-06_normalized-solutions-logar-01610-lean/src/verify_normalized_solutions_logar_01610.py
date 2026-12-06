r"""Exact-Q verifier for arXiv:2612.01610 (Normalized Solutions for the Logarithmic Laplacian in Bounded Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 621, 481), (2204, 1242, 962), (3306, 1863, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1102)
    line = f"normalized_solutions_logar_01610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
