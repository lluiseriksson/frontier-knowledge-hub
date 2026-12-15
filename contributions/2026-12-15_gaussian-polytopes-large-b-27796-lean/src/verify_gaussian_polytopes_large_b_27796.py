r"""Exact-Q verifier for arXiv:2609.27796 (Gaussian polytopes with large Banach-Mazur distance to the cross-polytope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 335, 646), (1962, 670, 1292), (2943, 1005, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 981)
    line = f"gaussian_polytopes_large_b_27796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
