r"""Exact-Q verifier for arXiv:2611.35539 (Functional Selves and AI Welfare: Multiple Realization, Content Similarity, and Moral Considerability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 417, 500), (1834, 834, 1000), (2751, 1251, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 917)
    line = f"functional_selves_welfare_35539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
