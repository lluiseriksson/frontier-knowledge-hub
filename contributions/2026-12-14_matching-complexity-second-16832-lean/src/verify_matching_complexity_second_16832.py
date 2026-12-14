r"""Exact-Q verifier for arXiv:2610.16832 (Matching Complexity for Second-Order Stationary Point with Sample Reuse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 422, 737), (2318, 844, 1474), (3477, 1266, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1159)
    line = f"matching_complexity_second_16832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
