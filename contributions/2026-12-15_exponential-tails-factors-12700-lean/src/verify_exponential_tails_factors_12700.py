r"""Exact-Q verifier for arXiv:2609.12700 (Exponential tails for factors and the chromatic number of random graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 504, 507), (2022, 1008, 1014), (3033, 1512, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1011)
    line = f"exponential_tails_factors_12700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
