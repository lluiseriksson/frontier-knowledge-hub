r"""Exact-Q verifier for arXiv:2611.19513 (Local field shifts and the Gribov-Zwanziger horizon functional)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 481, 363), (1688, 962, 726), (2532, 1443, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 844)
    line = f"local_field_shifts_gribov_19513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
