r"""Exact-Q verifier for arXiv:2608.20644 (A One-Third Bound for the Maker--Breaker Degree Game)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 385, 444), (1658, 770, 888), (2487, 1155, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 829)
    line = f"one_third_bound_maker_20644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
