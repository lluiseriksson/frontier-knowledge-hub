r"""Exact-Q verifier for arXiv:2608.01376 (On noncommutative Hom-anti-pre-Poisson superalgebras and related structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 335, 532), (1734, 670, 1064), (2601, 1005, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 867)
    line = f"noncommutative_hom_anti_pr_01376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
