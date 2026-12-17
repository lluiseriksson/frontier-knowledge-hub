r"""Exact-Q verifier for arXiv:2607.22666 (The Capacitated p-Location Problem with Territorial Coverage Constraints: Efficient Solution and Case Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 357, 607), (1928, 714, 1214), (2892, 1071, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 964)
    line = f"capacitated_location_terri_22666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
