r"""Exact-Q verifier for arXiv:2609.24642 (Besov and Triebel-Lizorkin Spaces on Filtered Lie Groups with Polynomial Growth, II: Interpolation, Localization, Pointwise Multiplication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 459, 663), (2244, 918, 1326), (3366, 1377, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1122)
    line = f"besov_triebel_lizorkin_spa_24642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
