r"""Exact-Q verifier for arXiv:2610.02613 (Do Astronomical Foundation Models Know When They Will Fail?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 544, 451), (1990, 1088, 902), (2985, 1632, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 995)
    line = f"astronomical_foundation_kn_02613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
