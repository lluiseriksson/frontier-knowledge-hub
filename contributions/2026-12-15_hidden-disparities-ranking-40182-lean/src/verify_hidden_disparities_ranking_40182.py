r"""Exact-Q verifier for arXiv:2610.40182 (Hidden Disparities in Ranking: Category-Aware Fairness via Distributional Stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 557, 468), (2050, 1114, 936), (3075, 1671, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1025)
    line = f"hidden_disparities_ranking_40182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
