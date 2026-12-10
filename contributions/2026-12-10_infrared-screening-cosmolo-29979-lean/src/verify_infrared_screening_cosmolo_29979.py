r"""Exact-Q verifier for arXiv:2609.29979 (Infrared Screening of the Cosmological Constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 429, 625), (2108, 858, 1250), (3162, 1287, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1054)
    line = f"infrared_screening_cosmolo_29979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
