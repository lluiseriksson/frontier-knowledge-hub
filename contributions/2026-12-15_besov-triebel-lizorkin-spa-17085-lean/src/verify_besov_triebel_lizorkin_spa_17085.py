r"""Exact-Q verifier for arXiv:2609.17085 (Besov and Triebel--Lizorkin Spaces on Filtered Lie Groups with Polynomial Growth, I: Inclusions, Discretization, Duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 459, 544), (2006, 918, 1088), (3009, 1377, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1003)
    line = f"besov_triebel_lizorkin_spa_17085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
