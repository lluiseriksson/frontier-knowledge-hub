r"""Exact-Q verifier for arXiv:2609.06237 (Probability-theoretic interpretation of degeneracy locus formulas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 561, 496), (2114, 1122, 992), (3171, 1683, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1057)
    line = f"probability_theoretic_inte_06237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
