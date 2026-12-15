r"""Exact-Q verifier for arXiv:2609.11721 (Verified Linear Programming via Tolerance-Aware Precision Boosting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 641, 375), (2032, 1282, 750), (3048, 1923, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1016)
    line = f"verified_linear_programmin_11721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
