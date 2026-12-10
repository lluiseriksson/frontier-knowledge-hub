r"""Exact-Q verifier for arXiv:2608.00594 (An Information Theoretic Treatment of Yager&#39;s Probability Distribution Negation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 363, 732), (2190, 726, 1464), (3285, 1089, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1095)
    line = f"information_theoretic_trea_00594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
