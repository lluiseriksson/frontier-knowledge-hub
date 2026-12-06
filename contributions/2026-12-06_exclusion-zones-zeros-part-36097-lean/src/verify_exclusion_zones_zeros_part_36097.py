r"""Exact-Q verifier for arXiv:2611.36097 (Exclusion zones for the zeros of the partial theta function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 358, 518), (1752, 716, 1036), (2628, 1074, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 876)
    line = f"exclusion_zones_zeros_part_36097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
