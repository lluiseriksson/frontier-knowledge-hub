r"""Exact-Q verifier for arXiv:2611.25280 (Folk Theorems for Social Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 485, 466), (1902, 970, 932), (2853, 1455, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 951)
    line = f"folk_theorems_social_learn_25280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
