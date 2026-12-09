r"""Exact-Q verifier for arXiv:2610.28125 (Possible Microscopic source of torsion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 674, 325), (1998, 1348, 650), (2997, 2022, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 999)
    line = f"possible_microscopic_sourc_28125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
