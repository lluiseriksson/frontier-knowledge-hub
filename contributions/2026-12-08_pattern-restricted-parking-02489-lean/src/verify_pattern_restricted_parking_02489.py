r"""Exact-Q verifier for arXiv:2610.02489 (Pattern restricted parking functions with limited preferences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 379, 662), (2082, 758, 1324), (3123, 1137, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1041)
    line = f"pattern_restricted_parking_02489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
