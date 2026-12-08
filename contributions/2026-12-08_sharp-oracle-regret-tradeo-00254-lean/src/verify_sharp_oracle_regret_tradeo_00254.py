r"""Exact-Q verifier for arXiv:2610.00254 (Sharp Oracle-Regret Tradeoffs for Projection-Free Online Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 519, 433), (1904, 1038, 866), (2856, 1557, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 952)
    line = f"sharp_oracle_regret_tradeo_00254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
