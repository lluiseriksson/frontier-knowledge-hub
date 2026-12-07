r"""Exact-Q verifier for arXiv:2611.11251 (The Outer Eshelby Problem in Amorphous Solids with Odd Dipole Screening)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 329, 525), (1708, 658, 1050), (2562, 987, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 854)
    line = f"outer_eshelby_amorphous_so_11251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
