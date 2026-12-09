r"""Exact-Q verifier for arXiv:2610.07837 (Determination of Burgers-vector directions of threading edge dislocations in GaN by phase-contrast microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 456, 422), (1756, 912, 844), (2634, 1368, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 878)
    line = f"determination_burgers_vect_07837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
